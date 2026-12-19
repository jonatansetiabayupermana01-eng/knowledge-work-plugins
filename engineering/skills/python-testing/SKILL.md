---
name: python-testing
description: Write, run or troubleshoot Python tests with pytest fixtures, parametrization, exception checks and mocks. Use for "parametrize this test" or "why is this fixture leaking state?" Return test cases and results. Use testing-strategy for cross-component plans.
---

# Test Python behavior with pytest

Inspect the project's Python version, package layout, test configuration, existing fixtures and prescribed runner. Pick a public behavior and an independent expected outcome. Keep file and environment changes isolated with temporary fixtures.

## Example

In this example, the exporter always writes a UTF-8 CSV with a fixed `name` column. An empty input produces a header-only file. The return value counts data records, excluding the header. Adapt the expectations and import to the project's actual contract.

```python
import csv
import pytest
from app.exports import export_jobs

@pytest.mark.parametrize(
    "jobs, expected",
    [([], []), ([{"name": "A,B"}], [{"name": "A,B"}])],
    ids=["empty", "embedded-comma"],
)
def test_export_jobs(tmp_path, jobs, expected):
    output = tmp_path / "jobs.csv"
    count = export_jobs(jobs, output)
    with output.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        assert reader.fieldnames == ["name"]
        assert list(reader) == expected
    assert count == len(expected)
```

Use `pytest.raises` with the specific exception for invalid inputs. Avoid broad assertions that would pass on setup errors. Patch an external dependency where the code under test looks it up, using a documented or recorded response. Keep separate integration coverage for the real boundary.

## Run and report

- Start with the relevant node ID, for example `python -m pytest tests/test_exports.py::test_export_jobs -q` if that file exists. For a regression, verify the intended failure before changing the implementation.
- Then run related tests and the project suite when feasible. Report the runner, failed and skipped cases, and any checks blocked by missing dependencies. Use project-defined coverage policy.
