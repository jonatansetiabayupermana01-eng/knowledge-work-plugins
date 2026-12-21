---
overrides: "bash ~/.claude/skills/skill-stocktake/scripts/quick-diff.sh"
overrides: "bash ~/.claude/skills/skill-stocktake/scripts/save-results.sh"
source: case
---
## Use the local quick scan script

**Replaces:** SKILL.md > Quick Scan Flow

**Rule:** Run [quick_scan.py](../../scripts/quick_scan.py) from the marketplace root with one relative path per changed skill file (Python 3.10+ and PyYAML). It reads each selected SKILL.md once and prints header and body issues as JSON; exit 0 means no findings, 1 findings, 2 invalid input.

```sh
python3 -I -B cowork-plugin-management/skills/skill-stocktake/scripts/quick_scan.py \
  data/skills/validate-data/SKILL.md \
  engineering/skills/testing-strategy/SKILL.md
```

**Reason:** The upstream flow calls `quick-diff.sh` and `save-results.sh` under `~/.claude/skills/`, which this fork does not ship.

**Evidence:** none yet (carried over from the fork; Needs a case).
