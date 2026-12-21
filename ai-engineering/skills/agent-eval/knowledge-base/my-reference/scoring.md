# Scoring matched trials

Read when computing success rates, time or cost per success.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Rates, time and cost per success

**Type:** example

**Rule:** Per task, divide successes by all observed attempts, failures and timeouts included; compare paired rates, average tasks with equal weight unless the evaluation says otherwise, and show wins, ties and losses. For uncertainty, resample whole tasks with their repeats. Report median time with spread and the timeout policy, and token counts split by input, output and cache. Cost per success is total matched spend, failures included, divided by successes; with zero successes it is undefined, and missing billing stays unknown. Show quality beside cost, and name no winner unless a trade-off was agreed.

**Reason:** SKILL.md > Metrics Collected lists pass rate and cost per task but not how to combine them across tasks or failed runs.

Four paired tasks, one attempt each: A has 3 successes for $0.60 and B has 2 for $0.50, so A costs $0.20 per success and B $0.25. Four tasks are weak evidence.

**Trigger case:** none yet.

**Evidence:** none yet.
