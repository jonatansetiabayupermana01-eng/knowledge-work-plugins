# Local rules: retro

This file keeps the fork's own version of this skill, used until 2026-12-20. SKILL.md now carries the upstream text from Matt Pocock (MIT). These rules add to that text. Where the two differ, follow these rules.

## Review a coding session

Use the current conversation or the session material the user supplies. If the user names another session without providing evidence, ask for a redacted excerpt. Keep private logs, unrelated sessions and home directories out of scope.

### Find the earliest avoidable mistake

1. Identify the intended outcome, what happened and how the problem was discovered. Cite a step, diff or test output. Separate observations from suspected causes.
2. Trace each repeated detour or failed check to the first point where a change could have helped. Check any supplied project guidance and test configuration before suggesting a new rule.
3. Match the remedy to the evidence. A hard-to-find entry point may need one navigation link. A repeatable error may need a fixture or an existing check wired into the test command. A judgment call may need a review example. For repeated tool calls, identify the duplicate information and suggest a narrower query.
4. Rank up to three proposals by likely impact and confidence. Give the evidence, proposed location, smallest change and a check that would show it worked. If no change is justified, say so.

For example, if a packaging test passed on a normal path but an archive under a hidden parent was empty, propose a hidden-parent fixture. Reopen the archive and verify the expected member is present.

Return proposals only. Use [writing-for-agents](../../writing-for-agents/SKILL.md) for wording changes. Do not edit files, change permissions, install hooks or publish findings as part of this review.
