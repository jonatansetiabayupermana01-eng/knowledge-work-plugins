# Turning counters into rates

Read when comparing counter samples or claiming an error trend.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Rate from two timestamped samples

**Type:** example

**Rule:** Divide the counter difference by the elapsed seconds between two timestamped samples, ideally from both ends of the link. After an interface reset, a counter wrap or samples that cannot be aligned, start a new baseline. With one sample, report the current state and ask for a second before claiming a trend, and do not add a total error count to the subcounts it already includes.

**Reason:** SKILL.md > How It Works says to compare increments but not how to compute a rate or what breaks the comparison.

A receive CRC counter moves from 400 to 460 over 120 seconds: 0.5 new errors per second. The total of 460 alone cannot show when the problem began.

**Trigger case:** none yet.

**Evidence:** none yet.
