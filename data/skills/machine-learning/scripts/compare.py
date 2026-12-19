"""Small supervised development comparison. No test-set input."""
import argparse
import csv
import hashlib
import json
import os
import platform
import re
import warnings
from decimal import Decimal, InvalidOperation
from pathlib import Path
from statistics import fmean, median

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


def validate_csv(path):
    """Prevent implicit index inference and silent padding of short rows."""
    with path.open(encoding="utf-8-sig", newline="") as stream:
        records = csv.reader(stream, strict=True)
        try:
            header = next(records, [])
            require(header and all(header) and len(header) == len(set(header)), "Check blank or duplicate headers.")
            for row in records:
                if row:
                    require(len(row) == len(header), f"Wrong CSV field count near line {records.line_num}.")
        except csv.Error as exc:
            raise ValueError(f"Malformed CSV near line {records.line_num}: {exc}") from exc


def validate_keys(values, field):
    """Flag ambiguous IDs rather than merge distinct legitimate codes."""
    seen = {}
    for token in values.unique():
        require(isinstance(token, str) and token.strip(), f"Missing {field}.")
        require(token == token.strip(), f"Remove surrounding whitespace in {field}.")
        key = Decimal(token) if re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?", token) else token
        require(key not in seen, f"Ambiguous numeric aliases in {field}. Standardize or prefix distinct codes.")
        seen[key] = token


def timestamps(series):
    iso = r"[0-9]{4}-[0-9]{2}-[0-9]{2}[T ][0-9]{2}:[0-9]{2}(?::[0-9]{2}(?:\.[0-9]{1,9})?)?(?:Z|[+-](?:[01][0-9]|2[0-3]):?[0-5][0-9])"
    require(series.str.fullmatch(iso, na=False).all(),
            "Time must be ISO 8601 with explicit timezone, e.g. 2025-01-31T09:00:00+07:00.")
    return pd.to_datetime(series, format="ISO8601", utc=True, errors="raise")


def choose(scores, classification, margin):
    """Keep the simpler model unless a practical gain holds across folds."""
    incumbent = "baseline"
    for name in ("linear", "forest"):
        old, new = scores[incumbent], scores[name]
        delta = [(y-x if classification else x-y) for x, y in zip(old, new)]
        scale = 1.0 if classification else fmean(old)
        if fmean(delta) > (margin + 1e-12) * scale and median(delta) > 1e-12 * scale:
            incumbent = name
    return incumbent


def describe(x, y, classification):
    info = {"feature_types": {}, "class_counts": y.value_counts().to_dict() if classification else {},
            "class_count": int(y.nunique()) if classification else None, "warnings": []}
    numeric_names = set(x.select_dtypes(include="number"))
    for name in x:
        column = x[name]
        kind = "numeric" if name in numeric_names else "categorical"
        info["feature_types"][name] = {"dtype": str(column.dtype), "as": kind}
        if kind == "categorical":
            values = column.dropna().astype(str).str.strip()
            numeric = values.str.fullmatch(r"(?:(?:[A-Za-z]{2,3}|[$£€¥₹])\s*)?[+-]?[\d., ]*\d[\d., ]*(?:%|[$£€¥₹]|[A-Za-z]{2,3})?")
            if numeric.any():
                info["warnings"].append(f"{name}: numeric-looking text encoded as categories. Check currency, separators and units.")
    return info


def partition(frame, y, cfg):
    k = cfg.folds
    require(2 <= k <= len(y), "Choose at least two feasible folds.")
    require(cfg.gap >= 0, "Gap must be nonnegative.")
    require(cfg.time or not cfg.gap, "Gap requires time mode.")
    if cfg.group:
        g = frame[cfg.group]
        validate_keys(g, "group ID")
        require(g.notna().all() and g.nunique() >= k, "Check missing or too few groups.")
        return list(GroupKFold(k).split(frame, y, g))
    if cfg.time:
        t = timestamps(frame[cfg.time])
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
    require(cfg.gap >= 0, "Gap must be nonnegative.")
    require(not cfg.out.exists(), "Choose a new output directory.")
    category = cfg.task == "classification"
    meta = [c for c in [cfg.target, cfg.time, cfg.group] if c is not None]
    cols = cfg.features + meta
    require(len(set(cols)) == len(cols), "Exclude target and split keys. Use unique features.")
    validate_csv(cfg.csv)
    frame = pd.read_csv(cfg.csv, dtype={c: str for c in meta})
    require(set(cols) <= set(frame), "Missing columns in CSV.")
    x, y = frame[cfg.features], frame[cfg.target]
    require(y.notna().all(), "Missing target.")
    require(all(not x[c].astype(str).equals(y) for c in x), "Exact target copy in features.")
    numeric_y = pd.to_numeric(y, errors="coerce")
    if numeric_y.notna().all():
        for c in x:
            values = pd.to_numeric(x[c], errors="coerce")
            require(not np.array_equal(values, numeric_y), "Numeric target copy in features.")
    if category:
        validate_keys(y, "class label")
        require(y.nunique() >= 2, "Classification needs two or more classes.")
    else:
        y = pd.to_numeric(y).astype(float)
        require(np.isfinite(y).all(), "Nonfinite target.")

    margin = getattr(cfg, "min_gain", 0.01)
    require(np.isfinite(margin) and margin >= 0, "Min gain must be finite and nonnegative.")
    profile = describe(x, y, category)
    if cfg.iid:
        duplicates = int(pd.concat([x, y], axis=1).duplicated().sum())
        require(not duplicates or getattr(cfg, "allow_repeats", False),
                f"{duplicates} duplicate feature/target rows in IID data. Check independence or group related records.")
        if duplicates:
            profile["warnings"].append(f"IID override: {duplicates} duplicate feature/target rows. Independence unverified.")
    for message in profile["warnings"]:
        warnings.warn(message, UserWarning)
    splits = partition(frame, y, cfg)
    names = ("baseline", "linear", "forest")
    scores = {n: [] for n in names}
    training = {n: [] for n in names}
    records = []
    for train, valid in splits:
        if category:
            require(set(y.iloc[train]) == set(y), "Training fold lacks a class. Revisit the split.")
        record = dict(train=train.tolist(), valid=valid.tolist(), predictions={}, train_predictions={})
        for n in names:
            model = candidate(n, x, category, cfg.seed).fit(x.iloc[train], y.iloc[train])
            for rows, dest, field in [(valid, scores, "predictions"), (train, training, "train_predictions")]:
                pred = model.predict(x.iloc[rows])
                score = (f1_score(y.iloc[rows], pred, average="macro", zero_division=0)
                         if category else mean_absolute_error(y.iloc[rows], pred))
                dest[n].append(float(score))
                record[field][n] = pred.tolist()
        records.append(record)
    summary = {}
    for n, values in scores.items():
        gaps = [(t-v if category else v-t) for t, v in zip(training[n], values)]
        summary[n] = dict(mean=fmean(values), sd=float(np.std(values)), folds=values,
                          train_folds=training[n], gaps=gaps, mean_gap=fmean(gaps))
    best = choose(scores, category, margin)
    evidence = dict(format="tabular-cv-2", profile=profile, min_gain=margin,
                    allow_repeats=bool(getattr(cfg, "allow_repeats", False)), csv_sha256=hashlib.sha256(cfg.csv.read_bytes()).hexdigest(),
                    rows=len(frame), task=cfg.task, target=cfg.target, features=cfg.features,
                    group=cfg.group, time=cfg.time, gap=cfg.gap, seed=cfg.seed,
                    metric="macro_f1" if category else "mae", folds=records, scores=summary,
                    selected=best, versions=dict(python=platform.python_version(), pandas=pd.__version__,
                                                 sklearn=sklearn.__version__, numpy=np.__version__))
    payload = json.dumps(evidence, allow_nan=False)
    if cfg.save_model:
        fitted = candidate(best, x, category, cfg.seed).fit(x, y)
    cfg.out.mkdir(mode=0o700, parents=True, exist_ok=False)

    def private(path):
        return os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb")

    with private(cfg.out / "evidence.json") as stream:
        stream.write(payload.encode("utf-8"))
    if cfg.save_model:
        with private(cfg.out / "model.joblib") as stream:
            joblib.dump(dict(features=cfg.features, model=fitted), stream)
    print(json.dumps(dict(profile=profile, min_gain=margin, development_scores=summary, metric=evidence["metric"], selected=best), indent=2))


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
    p.add_argument("--allow-repeats", action="store_true", help="IID only, confirm repeated examples are independent")
    p.add_argument("--min-gain", type=float, default=0.01, help="Required improvement over simpler model (absolute F1 or relative MAE)")
    p.add_argument("--gap", type=int, default=0, help="Omitted distinct time steps")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--folds", type=int, default=5)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--save-model", action="store_true", help="Refit selection on development rows")
    try:
        cfg = p.parse_args()
        require(cfg.iid or not cfg.allow_repeats, "--allow-repeats only applies to --iid.")
        compare(cfg)
    except (ValueError, OSError, KeyError, InvalidOperation, OverflowError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
