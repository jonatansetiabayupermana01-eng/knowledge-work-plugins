# What a prototype may touch

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Commit or branch only on request

**Type:** CORRECTION
**Replaces:** SKILL.md > Rules that apply to both

**Rule:** Do not write to external systems, publish, create a branch or commit unless the user asks. When the prototype is done, tell the user how to keep it, such as on a throwaway branch, and let them decide.

**Reason:** Rule 6 in the upstream section tells the model to commit the prototype to a throwaway branch and comment on the issue. That writes to the repository and the tracker without being asked, which a disposable experiment does not need.

**Trigger case:** none yet.

**Evidence:** none yet.

## Use synthetic data and no real credentials

**Type:** rule

**Rule:** Use synthetic data by default and keep production actions and real credentials out of the prototype.

**Reason:** SKILL.md > Rules that apply to both covers persistence but not data or credentials, and a demo file is easy to share by mistake.

**Trigger case:** none yet.

**Evidence:** none yet.
