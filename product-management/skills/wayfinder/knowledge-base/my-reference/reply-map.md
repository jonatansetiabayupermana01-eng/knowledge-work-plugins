# A decision map kept in the reply

Read when the map is kept in the reply, when wiring dependencies, or when resuming a map.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Table form when nothing is published

**Type:** example

**Rule:** When the map stays in the reply, give each open decision a stable local ID, its question, the IDs it depends on, the evidence needed and its state. Keep vaguer items in a separate unknowns list.

**Reason:** SKILL.md > The Map describes the map as tracker issues with native blocking. Without a tracker, the IDs and dependencies have to live in the map itself.

| ID | Decision | Depends on | Evidence | State |
|---|---|---|---|---|
| D1 | Must the report work offline? | None | Travel workflow | Open |
| D2 | Which export formats are required? | D1 | Target devices | Blocked |

**Trigger case:** none yet.

**Evidence:** none yet.

## Cycles, reopening and resumption

**Type:** rule

**Rule:** Check the map for missing IDs and dependency cycles; where two decisions depend on each other, propose a joint decision or an experiment that breaks the cycle. Record each resolution with its reason and the condition that would reopen it, and on resume recheck facts that may have changed before building on settled decisions.

**Reason:** SKILL.md > Work through the map records answers but not when they stop holding, and a cycle leaves no ticket on the frontier.

**Trigger case:** none yet.

**Evidence:** none yet.
