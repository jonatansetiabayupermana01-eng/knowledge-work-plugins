"""Check recorded folds and scores without fitting or deserializing a model."""
import argparse
import csv
import hashlib
import json
import math
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path
from statistics import fmean, median, pstdev

import pandas as pd


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def validate_csv(path):
    """Reject shifted fields independently of the recorded file hash."""
    with path.open(encoding="utf-8-sig", newline="") as stream:
        records = csv.reader(stream, strict=True)
        try:
            header = next(records, [])
            check(header and all(header) and len(header) == len(set(header)), "Check blank or duplicate headers.")
            for row in records:
                if row:
                    check(len(row) == len(header), f"Wrong CSV field count near line {records.line_num}.")
        except csv.Error as exc:
            raise ValueError(f"Malformed CSV near line {records.line_num}: {exc}") from exc


def number(x):
    return type(x) in (int, float) and math.isfinite(x)


def same(actual, reported, context):
    check(number(reported) and math.isclose(actual, reported, rel_tol=1e-9, abs_tol=1e-12),
          f"{context}: computed {actual}, reported {reported}")


def validate_keys(values, field):
    """Flag ambiguous IDs rather than merge distinct legitimate codes."""
    seen = {}
    for token in values.unique():
        check(isinstance(token, str) and token.strip(), f"Missing {field}.")
        check(token == token.strip(), f"Remove surrounding whitespace in {field}.")
        key = Decimal(token) if re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?", token) else token
        check(key not in seen, f"Ambiguous numeric aliases in {field}. Standardize or prefix distinct codes.")
        seen[key] = token


def timestamps(series):
    iso = r"[0-9]{4}-[0-9]{2}-[0-9]{2}[T ][0-9]{2}:[0-9]{2}(?::[0-9]{2}(?:\.[0-9]{1,9})?)?(?:Z|[+-](?:[01][0-9]|2[0-3]):?[0-5][0-9])"
    check(series.str.fullmatch(iso, na=False).all(),
            "Time must be ISO 8601 with explicit timezone, e.g. 2025-01-31T09:00:00+07:00.")
    return pd.to_datetime(series, format="ISO8601", utc=True, errors="raise")


def macro_f1(truth, pred, labels, *, legacy=False):
    check(all(isinstance(x, str) and x in labels for x in pred), "Unknown predicted class.")
    terms = []
    for label in (labels if legacy else sorted(set(truth) | set(pred))):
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
    check(e["format"] in ("tabular-cv-1", "tabular-cv-2"), "Unsupported evidence format.")
    legacy = e["format"] == "tabular-cv-1"
    notes = []
    if legacy:
        notes.append("Legacy policy: fixed global classes, highest mean utility and no training-gap evidence.")
    check(e["csv_sha256"] == hashlib.sha256(csv.read_bytes()).hexdigest(), "Source CSV hash mismatch.")
    validate_csv(csv)
    data = pd.read_csv(csv, dtype={c: str for c in (e["target"], e["time"], e["group"]) if c is not None})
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
    check(all(not data[c].astype(str).equals(y) for c in e["features"]), "Feature duplicates target.")
    classification = e["task"] == "classification"
    check((e["task"], e["metric"]) in [("classification", "macro_f1"), ("regression", "mae")],
          "Unexpected metric or task.")
    numeric_y = pd.to_numeric(y, errors="coerce")
    if numeric_y.notna().all():
        for c in e["features"]:
            check(not pd.to_numeric(data[c], errors="coerce").eq(numeric_y).all(),
                  "Numeric feature duplicates target.")
    if classification:
        validate_keys(y, "class label")
        labels = set(y)
        check(len(labels) > 1, "Insufficient classes.")
    else:
        y = pd.to_numeric(y).astype(float)
        check(all(map(math.isfinite, y)), "Nonfinite label.")

    if not legacy:
        check(type(e.get("seed")) is int and 0 <= e["seed"] < 2**32, "Invalid seed.")
        margin, allow = e["min_gain"], e["allow_repeats"]
        check(number(margin) and margin >= 0, "Invalid practical gain.")
        check(type(allow) is bool and not (allow and (time or group)), "Invalid repeat override.")
        profile = e["profile"]
        check(profile["class_count"] == (len(labels) if classification else None), "Wrong class count.")
        check(profile["class_counts"] == (y.value_counts().to_dict() if classification else {}), "Wrong class totals.")
        types = profile["feature_types"]
        check(set(types) == set(e["features"]), "Feature profile mismatch.")
        for col in e["features"]:
            kind = "numeric" if col in data.select_dtypes(include="number") else "categorical"
            check(types[col]["as"] == kind, f"{col}: feature treatment changed.")
            # pandas 3 infers str for text columns previously read as object.
            recorded, current = types[col].get("dtype"), str(data[col].dtype)
            check(recorded == current or (recorded in ("object", "str") and current in ("object", "str")),
                  f"{col}: feature dtype changed from {recorded} to {current}.")
    if not group and not time:
        copies = int(pd.concat([data[e["features"]], y], axis=1).duplicated().sum())
        if copies:
            check(not legacy and allow, f"{copies} duplicate IID rows. Verify independence or use groups.")
            notes.append(f"Override allowed {copies} duplicate IID rows. Independence unresolved.")
    folds = e["folds"]
    check(isinstance(folds, list) and len(folds) >= 2, "Need at least two folds.")
    universe = set(range(n))
    expected = universe
    if group:
        validate_keys(data[group], "group ID")
    if time:
        times = timestamps(data[time])
        check(times.notna().all(), "Missing time.")
        ordered = sorted(times.unique())
        width = len(ordered) // (len(folds) + 1)
        start = len(ordered) - len(folds) * width
        check(width and start > gap, "Invalid time window.")
        expected = set(data.index[times.isin(ordered[start:])])
    names = ("baseline", "linear", "forest")
    scores = {name: [] for name in names}
    training = {name: [] for name in names}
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
        partitions = [("valid", "predictions", scores)]
        if not legacy:
            partitions.append(("train", "train_predictions", training))
        for split, field, result in partitions:
            truth = y.iloc[fold[split]].tolist()
            check(set(fold[field]) == set(names), f"{at}: candidate mismatch")
            for name in names:
                pred = fold[field][name]
                check(isinstance(pred, list) and len(pred) == len(truth), f"{at}: prediction count")
                if classification:
                    score = macro_f1(truth, pred, labels, legacy=legacy)
                else:
                    check(all(map(number, pred)), f"{at}: nonfinite prediction")
                    score = fmean(abs(a-b) for a, b in zip(truth, pred))
                if name == "baseline":
                    if classification:
                        check(all(x == baseline for x in pred), f"{at}: wrong baseline")
                    else:
                        for x in pred:
                            same(baseline, x, at + " median baseline")
                result[name].append(score)
    check(seen == expected, "Incomplete validation coverage.")
    check(set(e["scores"]) == set(names), "Wrong candidates in summary.")
    for name, values in scores.items():
        s = e["scores"][name]
        check(len(s["folds"]) == len(values), "Wrong fold count.")
        for i, v in enumerate(values):
            same(v, s["folds"][i], f"{name} fold {i+1}")
        same(fmean(values), s["mean"], name + " mean")
        same(pstdev(values), s["sd"], name + " sd")
        if not legacy:
            gaps = [(t-v if classification else v-t) for t, v in zip(training[name], values)]
            for key, measured in (("train_folds", training[name]), ("gaps", gaps)):
                check(len(s[key]) == len(values), "Invalid training score or gap count.")
                for i, actual in enumerate(measured):
                    same(actual, s[key][i], f"{name} {key} fold {i+1}")
            same(fmean(gaps), s["mean_gap"], name + " mean gap")
    means = {k: fmean(v) for k, v in scores.items()}
    if legacy:
        best = (max if classification else min)(names, key=means.get)
    else:
        best = "baseline"
        direction = 1 if classification else -1
        for challenger in names[1:]:
            gain = direction * (means[challenger]-means[best])
            scale = 1.0 if classification else means[best]
            typical = median(direction * (a - b) for a, b in zip(scores[challenger], scores[best]))
            if gain > (margin + 1e-12) * scale and typical > 1e-12 * scale:
                best = challenger
    check(best == e["selected"], "Selection inconsistent with recorded policy.")
    overfit = None if legacy else {k: dict(train_mean=fmean(training[k]), valid_mean=means[k],
                                         mean_gap=e["scores"][k]["mean_gap"]) for k in names}
    return dict(checks="recorded partitions, baseline and scores agree", evaluated_rows=len(seen),
                metric=e["metric"], means=means, selected=best, warnings=notes,
                overfitting_diagnostics=overfit,
                unresolved=["actual fit history", "feature availability and proxies",
                            "split suitability", "test reuse", "generalization"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("evidence", type=Path)
    cfg = parser.parse_args()
    try:
        print(json.dumps(replay(cfg.csv, cfg.evidence), indent=2, allow_nan=False))
    except (ValueError, TypeError, OSError, KeyError, IndexError, OverflowError, InvalidOperation) as exc:
        parser.exit(1, f"Check failed or evidence incomplete: {exc}\n")
