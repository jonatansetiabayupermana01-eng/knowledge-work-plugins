"""Check recorded folds and scores without fitting or deserializing a model."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean, pstdev

import pandas as pd


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def number(x):
    return type(x) in (int, float) and math.isfinite(x)


def same(actual, reported, context):
    check(number(reported) and math.isclose(actual, reported, rel_tol=1e-9, abs_tol=1e-12),
          f"{context}: computed {actual}, reported {reported}")


def macro_f1(truth, pred, labels):
    check(all(isinstance(x, str) and x in labels for x in pred), "Unknown predicted class.")
    terms = []
    for label in labels:
        hits = sum(a == b == label for a, b in zip(truth, pred))
        denom = truth.count(label) + pred.count(label)
        terms.append(2 * hits / denom if denom else 0.0)
    return fmean(terms)


def indices(values, n, context):
    check(isinstance(values, list) and values, f"{context}: missing indices")
    check(all(type(i) is int and 0 <= i < n for i in values), f"{context}: invalid index")
    check(len(set(values)) == len(values), f"{context}: duplicate index")
    return set(values)


def replay(csv, report):
    e = json.loads(report.read_text(encoding="utf-8"))
    check(e["format"] == "tabular-cv-1", "Unsupported evidence format.")
    check(e["csv_sha256"] == hashlib.sha256(csv.read_bytes()).hexdigest(), "Source CSV hash mismatch.")
    data = pd.read_csv(csv, dtype=str)
    n = len(data)
    check(e["rows"] == n, "Wrong row count.")
    target, group, time, gap = e["target"], e["group"], e["time"], e["gap"]
    check(not (group and time), "Combined split needs manual review.")
    check(type(gap) is int and gap >= 0 and (time or gap == 0), "Bad time gap.")
    cols = [c for c in [target, group, time] if c is not None] + e["features"]
    check(e["features"] and len(set(cols)) == len(cols) and set(cols) <= set(data),
          "Missing, repeated or reserved feature.")
    y = data[target]
    check(y.notna().all(), "Missing outcomes.")
    check(all(not data[c].equals(y) for c in e["features"]), "Feature duplicates target.")
    classification = e["task"] == "classification"
    check((e["task"], e["metric"]) in [("classification", "macro_f1"), ("regression", "mae")],
          "Unexpected metric or task.")
    numeric_y = pd.to_numeric(y, errors="coerce")
    if numeric_y.notna().all():
        for c in e["features"]:
            check(not pd.to_numeric(data[c], errors="coerce").astype(float).equals(numeric_y.astype(float)),
                  "Numeric feature duplicates target.")
    if classification:
        labels = set(y)
        check(len(labels) > 1, "Insufficient classes.")
    else:
        y = pd.to_numeric(y).astype(float)
        check(all(map(math.isfinite, y)), "Nonfinite label.")

    folds = e["folds"]
    check(isinstance(folds, list) and len(folds) >= 2, "Need at least two folds.")
    universe = set(range(n))
    expected = universe
    if group:
        check(data[group].notna().all(), "Missing group.")
    if time:
        times = pd.to_datetime(data[time], utc=True, errors="raise")
        check(times.notna().all(), "Missing time.")
        ordered = sorted(times.unique())
        width = len(ordered) // (len(folds) + 1)
        start = len(ordered) - len(folds) * width
        check(width and start > gap, "Invalid time window.")
        expected = set(data.index[times.isin(ordered[start:])])
    names = ("baseline", "linear", "forest")
    scores = {name: [] for name in names}
    seen = set()
    for i, fold in enumerate(folds):
        at = f"fold {i+1}"
        train = indices(fold["train"], n, at)
        valid = indices(fold["valid"], n, at)
        check(train.isdisjoint(valid), f"{at}: train/validation overlap")
        check(seen.isdisjoint(valid), f"{at}: validation row reused")
        seen.update(valid)
        if time:
            t = start + i * width
            check(train == set(data.index[times.isin(ordered[:t-gap])]), f"{at}: time boundary or gap")
            check(valid == set(data.index[times.isin(ordered[t:t+width])]), f"{at}: time window")
        else:
            check(train | valid == universe, f"{at}: incomplete membership")
        if group:
            check(set(data[group].iloc[fold["train"]]).isdisjoint(data[group].iloc[fold["valid"]]),
                  f"{at}: shared group")
        train_y = y.iloc[fold["train"]]
        if classification:
            check(set(train_y) == labels, f"{at}: missing training class")
            baseline = train_y.mode().iloc[0]
        else:
            baseline = float(train_y.median())
        truth = y.iloc[fold["valid"]].tolist()
        check(set(fold["predictions"]) == set(names), f"{at}: candidate mismatch")
        for name in names:
            pred = fold["predictions"][name]
            check(isinstance(pred, list) and len(pred) == len(valid), f"{at}: prediction count")
            if classification:
                score = macro_f1(truth, pred, labels)
            else:
                check(all(map(number, pred)), f"{at}: nonfinite prediction")
                score = fmean(abs(a-b) for a, b in zip(truth, pred))
            if name == "baseline":
                if classification:
                    check(all(x == baseline for x in pred), f"{at}: wrong baseline")
                else:
                    for x in pred:
                        same(baseline, x, at + " median baseline")
            scores[name].append(score)
    check(seen == expected, "Incomplete validation coverage.")
    check(set(e["scores"]) == set(names), "Wrong candidates in summary.")
    for name, values in scores.items():
        s = e["scores"][name]
        check(len(s["folds"]) == len(values), "Wrong fold count.")
        for i, v in enumerate(values):
            same(v, s["folds"][i], f"{name} fold {i+1}")
        same(fmean(values), s["mean"], name + " mean")
        same(pstdev(values), s["sd"], name + " sd")
    best = (max if classification else min)(names, key=lambda name: e["scores"][name]["mean"])
    check(best == e["selected"], "Selection inconsistent with reported means.")
    return dict(checks="recorded partitions, baseline and scores agree", evaluated_rows=len(seen),
                metric=e["metric"], means={k: fmean(v) for k, v in scores.items()}, selected=best,
                unresolved=["actual fit history", "feature availability and proxies",
                            "split suitability", "test reuse", "generalization"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("evidence", type=Path)
    cfg = parser.parse_args()
    try:
        print(json.dumps(replay(cfg.csv, cfg.evidence), indent=2, allow_nan=False))
    except (ValueError, TypeError, OSError, KeyError, IndexError, OverflowError) as exc:
        parser.exit(1, f"Check failed or evidence incomplete: {exc}\n")
