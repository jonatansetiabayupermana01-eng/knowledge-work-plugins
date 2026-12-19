"""Compare A/C human grades on a complete paired set. This script never invokes a provider."""
from argparse import ArgumentParser
from pathlib import Path
from decimal import Decimal
from statistics import median
import json
import math

CASES = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
SKILLS = sorted({case["skill"] for case in CASES})
METRICS = ("input_tokens", "output_tokens", "seconds", "cost_usd")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def score(rows, skills=SKILLS, repeats=1):
    """Require at least baseline quality on each case and every critical check on C."""
    require(type(repeats) is int and repeats > 0, "Invalid repeat count")
    require(skills and set(skills) <= set(SKILLS), "Unknown or empty skill selection")
    ids = {c["id"] for c in CASES if c["skill"] in skills}
    require(isinstance(rows, list), "Expected an array of grades")
    indexed = {}
    for row in rows:
        require(isinstance(row, dict), "Grade must be an object")
        case, repeat, variant = row["id"], row["repeat"], row["variant"]
        require(case in ids and variant in ("A", "C"), "Unexpected case or variant")
        require(type(repeat) is int and 1 <= repeat <= repeats, "Invalid repeat")
        key = (case, repeat, variant)
        require(key not in indexed, f"Duplicate run {key}")
        for name in ("critical", "quality"):
            require(type(row[name]) is bool, f"Expected boolean {name} for {key}")
        for name in ("model", "settings", "evidence"):
            require(isinstance(row[name], str) and row[name].strip(), f"Missing {name} for {key}")
        for name in METRICS:
            value = row.get(name)
            if value is None:
                continue
            allowed = (int,) if name.endswith("_tokens") else (int, float)
            require(type(value) in allowed and math.isfinite(value) and value >= 0,
                    f"Invalid {name} for {key}")
        indexed[key] = row

    failures = []
    for case in sorted(ids):
        for repeat in range(1, repeats + 1):
            pair = [(case, repeat, v) for v in ("A", "C")]
            require(all(key in indexed for key in pair), f"Missing pair {case} #{repeat}")
            a, c = (indexed[key] for key in pair)
            require(all(a[k] == c[k] for k in ("model", "settings")),
                    f"Unmatched conditions {case} #{repeat}")
            if not c["critical"]:
                failures.append([case, repeat, "critical failure"])
            if a["quality"] and not c["quality"]:
                failures.append([case, repeat, "quality regression"])

    summaries = {}
    for variant in ("A", "C"):
        group = [r for r in rows if r["variant"] == variant]
        totals = {}
        for name in METRICS:
            values = [r.get(name) for r in group]
            if None in values:
                totals[name] = None
            elif name == "seconds":
                totals["seconds"] = median(values)
            elif name == "cost_usd":
                totals[name] = str(sum(Decimal(str(v)) for v in values))
            else:
                totals[name] = sum(values)
        totals["median_seconds"] = totals.pop("seconds")
        totals["total_tokens"] = (None if None in (totals["input_tokens"], totals["output_tokens"])
                                  else totals["input_tokens"] + totals["output_tokens"])
        for name in ("critical", "quality"):
            totals[name + "_passed"] = sum(r[name] for r in group)
        summaries[variant] = totals
    return {"paired_cases": len(ids) * repeats, "skills": sorted(set(skills)),
            "grades_passed": not failures, "failures": failures, "measurements": summaries}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("grades", type=Path)
    parser.add_argument("--skill", action="append", choices=SKILLS)
    parser.add_argument("--repeats", type=int, default=1)
    args = parser.parse_args()
    try:
        result = score(json.loads(args.grades.read_text(encoding="utf-8")),
                       args.skill or SKILLS, args.repeats)
    except (KeyError, TypeError, ValueError, OverflowError, OSError) as exc:
        parser.error(f"Invalid or incomplete benchmark: {exc}")
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0 if result["grades_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
