---
name: wayfinder
description: Map a large product decision across multiple sessions when the destination is clear but several dependent choices remain open. Use for "map the open decisions for our launch" or "resume last week’s decision map." Return dependencies between choices before scheduling work.
---

# Map decisions across sessions

Start from the most recent brief or prior decision map. If the path is already clear, return the next action directly. Use a Markdown map in the reply or a requested file. No tracker is required.

1. Name the destination, completion test, constraints and explicit exclusions. Keep facts distinct from preferences.
2. Give each unresolved decision a stable local ID, question, evidence needed, prerequisite IDs and status. Leave speculative work in an unknowns list until it can be specified.
3. Check for missing IDs and dependency cycles. Where two choices depend on each other, identify a joint decision or an experiment that breaks the cycle.
4. List decisions ready now. Pick the one with the greatest effect on the remaining paths. Present alternatives, consequences and the strongest current evidence.
5. Record each resolution, rationale and reopening condition. On resume, verify changing facts, preserve settled decisions and revise only affected branches. End with the next question and where its answer will be recorded.

| ID | Decision | Depends on | Evidence | State |
|---|---|---|---|---|
| D1 | Must the report work offline? | None | Travel workflow | Open |
| D2 | Which export formats are required? | D1 | Target devices | Blocked |

Keep the map focused on decisions. Implementation, issue publication and sprint scheduling require their own scope.
