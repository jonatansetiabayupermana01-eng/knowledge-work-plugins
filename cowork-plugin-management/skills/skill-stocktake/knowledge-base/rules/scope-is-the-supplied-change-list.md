---
overrides: "| `~/.claude/skills/` | Global skills (all projects) |"
source: case
---
## Scope is the supplied change list

**Replaces:** SKILL.md > Scope

**Rule:** Review only the plugin skills named in the user's file list or diff, from the repository root; ask for the list if it is missing. A changed script or reference selects the skill that owns it. Skip hidden directories, global settings, personal logs and unrelated files.

**Reason:** The upstream section scans `~/.claude/skills/` and project skill folders, which reaches global and private files this repository's plugins do not need.

**Evidence:** none yet (carried over from the fork; Needs a case).
