# Which session evidence to use, and how to cite it

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Use only the session material you were given

**Type:** CORRECTION
**Replaces:** SKILL.md > Steps

**Rule:** Review the current conversation or the material the user supplies. If they name another session without supplying it, ask for a redacted excerpt; do not search session logs, unrelated sessions or home directories.

**Reason:** Step 2 of the upstream section says to search session logs on this machine, which can pull private or unrelated history into the review.

**Trigger case:** none yet.

**Evidence:** none yet.

## Tie each proposal to evidence and a check

**Type:** example

**Rule:** For each proposal, cite the step, diff or test output behind it, keeping observations apart from suspected causes, and give the smallest change plus a check that would show it worked. If nothing is justified, say so.

**Reason:** SKILL.md > Steps orders candidates by severity but asks for no evidence or success check, so a proposal can rest on a guess.

A packaging test passed on a normal path, but an archive under a hidden parent folder was empty: propose a hidden-parent fixture, then reopen the archive and confirm the expected file is in it.

**Trigger case:** none yet.

**Evidence:** none yet.
