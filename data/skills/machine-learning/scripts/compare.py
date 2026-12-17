"""Small supervised development comparison. No test-set input."""
import argparse
import csv
import hashlib
import json
import platform
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import f1_score, mean_absolute_error
from sklearn.model_selection import GroupKFold, KFold, StratifiedKFold, TimeSeriesSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def require(ok, message):
    if not ok:
        raise ValueError(message)


def partition(frame, y, cfg):
    k = cfg.folds
    require(2 <= k <= len(y), "Choose at least two feasible folds.")
    require(cfg.gap >= 0 and (cfg.time or not cfg.gap), "Gap requires time mode.")
    if cfg.group:
        g = frame[cfg.group]
        require(g.notna().all() and g.nunique() >= k, "Check missing or too few groups.")
        return list(GroupKFold(k).split(frame, y, g))
    if cfg.time:
        t = pd.to_datetime(frame[cfg.time], utc=True, errors="raise")
        require(t.notna().all(), "Missing timestamp.")
        dates = t.sort_values().unique()
        return [(np.flatnonzero(t.isin(dates[a])), np.flatnonzero(t.isin(dates[b])))
                for a, b in TimeSeriesSplit(k, gap=cfg.gap).split(dates)]
    require(cfg.iid, "Confirm independence or specify group/time.")
    if cfg.task == "classification":
        require(y.value_counts().min() >= k, "Too few rows per class for stratification.")
        splitter = StratifiedKFold(k, shuffle=True, random_state=cfg.seed)
    else:
        splitter = KFold(k, shuffle=True, random_state=cfg.seed)
    return list(splitter.split(frame, y))


def candidate(name, x, classification, seed):
    if name == "baseline":
        return DummyClassifier(strategy="prior") if classification else DummyRegressor(strategy="median")
    numeric = list(x.select_dtypes(include="number"))
    nominal = [c for c in x if c not in numeric]
    transform = ColumnTransformer([
        ("numeric", make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True),
                                  StandardScaler()), numeric),
        ("category", OneHotEncoder(handle_unknown="ignore"), nominal)
    ])
    if name == "linear":
        model = LogisticRegression(max_iter=2000, random_state=seed) if classification else Ridge(solver="lsqr")
    else:
        forest = RandomForestClassifier if classification else RandomForestRegressor
        model = forest(n_estimators=100, min_samples_leaf=2, random_state=seed, n_jobs=1)
    return make_pipeline(transform, model)


def compare(cfg):
    require(not cfg.out.exists(), "Choose a new output directory.")
    category = cfg.task == "classification"
    meta = [c for c in [cfg.target, cfg.time, cfg.group] if c is not None]
    cols = cfg.features + meta
    require(len(set(cols)) == len(cols), "Exclude target and split keys. Use unique features.")
    with cfg.csv.open(encoding="utf-8-sig", newline="") as stream:
        header = next(csv.reader(stream), [])
    require(header and all(header) and len(header) == len(set(header)), "Check blank or duplicate headers.")
    frame = pd.read_csv(cfg.csv, dtype={c: str for c in meta})
    require(set(cols) <= set(frame), "Missing columns in CSV.")
    x, y = frame[cfg.features], frame[cfg.target]
    require(y.notna().all(), "Missing target.")
    require(all(not x[c].astype(str).equals(y) for c in x), "Exact target copy in features.")
    numeric_y = pd.to_numeric(y, errors="coerce")
    if numeric_y.notna().all():
        for c in x.select_dtypes(include="number"):
            require(not np.array_equal(x[c], numeric_y), "Numeric target copy in features.")
    if category:
        require(y.nunique() >= 2, "Classification needs two or more classes.")
    else:
        y = pd.to_numeric(y).astype(float)
        require(np.isfinite(y).all(), "Nonfinite target.")

    splits = partition(frame, y, cfg)
    names = ("baseline", "linear", "forest")
    scores = {n: [] for n in names}
    records = []
    for train, valid in splits:
        if category:
            require(set(y.iloc[train]) == set(y), "Training fold lacks a class. Revisit the split.")
        record = dict(train=train.tolist(), valid=valid.tolist(), predictions={})
        for n in names:
            model = candidate(n, x, category, cfg.seed).fit(x.iloc[train], y.iloc[train])
            pred = model.predict(x.iloc[valid])
            score = (f1_score(y.iloc[valid], pred, labels=sorted(y.unique()), average="macro",
                              zero_division=0) if category else mean_absolute_error(y.iloc[valid], pred))
            scores[n].append(float(score))
            record["predictions"][n] = pred.tolist()
        records.append(record)
    summary = {n: dict(mean=float(np.mean(v)), sd=float(np.std(v)), folds=v) for n, v in scores.items()}
    best = (max if category else min)(names, key=lambda n: summary[n]["mean"])
    evidence = dict(format="tabular-cv-1", csv_sha256=hashlib.sha256(cfg.csv.read_bytes()).hexdigest(),
                    rows=len(frame), task=cfg.task, target=cfg.target, features=cfg.features,
                    group=cfg.group, time=cfg.time, gap=cfg.gap, seed=cfg.seed,
                    metric="macro_f1" if category else "mae", folds=records, scores=summary,
                    selected=best, versions=dict(python=platform.python_version(), pandas=pd.__version__,
                                                 sklearn=sklearn.__version__, numpy=np.__version__))
    payload = json.dumps(evidence, allow_nan=False)
    if cfg.save_model:
        fitted = candidate(best, x, category, cfg.seed).fit(x, y)
    cfg.out.mkdir(parents=True, exist_ok=False)
    (cfg.out / "evidence.json").write_text(payload, encoding="utf-8")
    if cfg.save_model:
        joblib.dump(dict(features=cfg.features, model=fitted), cfg.out / "model.joblib")
    print(json.dumps(dict(development_scores=summary, metric=evidence["metric"], selected=best), indent=2))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv", type=Path)
    p.add_argument("--task", choices=["classification", "regression"], required=True)
    p.add_argument("--target", required=True)
    p.add_argument("--features", nargs="+", required=True)
    split = p.add_mutually_exclusive_group(required=True)
    split.add_argument("--iid", action="store_true", help="Independent rows only")
    split.add_argument("--group", help="Hold out whole entities by column")
    split.add_argument("--time", help="Expand over distinct UTC timestamps by column")
    p.add_argument("--gap", type=int, default=0, help="Omitted distinct time steps")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--folds", type=int, default=5)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--save-model", action="store_true", help="Refit selection on development rows")
    try:
        compare(p.parse_args())
    except (ValueError, OSError, KeyError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
