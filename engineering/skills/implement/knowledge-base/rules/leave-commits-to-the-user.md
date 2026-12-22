---
overrides: "Once done, commit your work to the current branch."
overrides: "Commit any fixes on top."
source: case
---
## Leave commits to the user

**Replaces:** SKILL.md > "Once done, commit your work to the current branch." and "Commit any fixes on top."

**Rule:** Leave the changes uncommitted unless the user asks for a commit, and run code-review on the uncommitted diff instead of on commits. Report the changed files, the checks run and the review findings. Pushes, pull requests and tracker updates also wait for the user.

**Reason:** The user reviews and commits every change. A commit made by the skill mixes reviewed and unreviewed work on the current branch and has to be undone by hand. The fork's implement skill (used until 2026-12-22) had the same limit.

**Evidence:** none yet (carried over from the fork; Needs a case).
