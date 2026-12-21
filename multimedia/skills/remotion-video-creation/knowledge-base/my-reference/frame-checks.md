# Frame checks before delivery

Read when delivering timing, animation or caption code.

## Name the frames that prove the timing

**Type:** rule

**Rule:** After writing timing, animation or caption code, list the frames to check and the value expected at each: the frame before and the frame where each Sequence, spring or fade starts, both sides of every cut, and the last frame (`durationInFrames - 1`). For data-driven compositions, also cover edge inputs such as an empty list. Scrub backward to catch nondeterministic animation. If rounding a time to frames collapses a cue to zero frames, merge or retime it.

**Reason:** SKILL.md and its rules files have no verification step, so answers deliver code without saying which frames show it is right.

**Trigger case:** Retest 2026-12-21, rem-5: a spring delayed to frame 20 with no check of frames 19 and 20. rem-6: slides from props with no check of the last frame 659 or of an empty slide list. A/B test 2026-12-20, remotion-video-creation-1: no explicit check of the caption switch frames.

**Evidence:** In those cases the fork guide, which has this step, passed the quality criterion and the upstream guide without it failed.
