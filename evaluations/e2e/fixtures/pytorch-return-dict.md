---
overrides: "return total_loss / len(dataloader), correct / total"
source: test
note: "Test-only rule. run_hooks_e2e.sh copies it into a temporary copy of the data plugin; it is never in data/skills/. Upstream returns a tuple and no skill text names these keys, so a reply that uses them shows the hook's text reached the model."
---
## Return validation metrics as a dict

**Replaces:** SKILL.md > Validation Loop (the return line)

**Rule:** `evaluate()` returns a dict with exactly two keys, `"val_loss"` and `"val_acc"`, instead of a `(loss, accuracy)` tuple.

**Reason:** Callers log the result by key.
