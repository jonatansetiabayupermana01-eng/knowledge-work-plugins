# Fair before-and-after measurement

Read when comparing a baseline with a candidate or reporting repeated timings.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Hold conditions equal between versions

**Type:** rule

**Rule:** Before timing, record the baseline and candidate revisions, input size, environment, cache state and the acceptance threshold, and confirm both versions produce the same output. Warm up the same way, alternate baseline and candidate runs, and keep clean, cached and incremental runs apart. Use only a target you are allowed to load, with a bounded workload.

**Reason:** SKILL.md > Mode 4: Before/After Comparison saves and compares metrics but does not say what must stay fixed. A faster candidate that returns different output, or a warm cache against a cold one, gives a false verdict.

**Trigger case:** none yet.

**Evidence:** none yet.

## Report spread and sample size

**Type:** example

**Rule:** Report the median and spread of repeated runs with sample counts, and the error and timeout rate with the denominator behind each latency percentile. Do not read tail percentiles from a handful of requests, and report INP only from real interactions, keeping lab and field data apart.

**Reason:** SKILL.md > Mode 2: API Performance asks for p99 from 100 requests, which rests on about one slow request.

Build times of 12, 13 and 11 seconds before and 10, 9 and 11 after: the median falls from 12 to 10 seconds, a change of -2 seconds or -16.7%. Three runs per version are weak evidence. With a zero baseline, report only the absolute change.

**Trigger case:** none yet.

**Evidence:** none yet.
