# Frame-accurate cuts

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Re-encode when the cut point matters

**Type:** CORRECTION
**Replaces:** SKILL.md > Extract segment by timestamp

**Rule:** For a precise cut, re-encode instead of stream copying, map the intended tracks explicitly, and write to a fresh path. Probe the source before and the result after.

```sh
ffprobe -v error -show_streams -show_format -of json input.mp4
ffmpeg -n -v error -i input.mp4 -ss 12.5 -t 8 -map 0:V:0 -map '0:a:0?' -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart cut.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of json cut.mp4
```

`0:V:0` takes the first video stream that is not cover art, and `0:a:0?` the first audio track if there is one. This assumes compatible SDR footage with even dimensions.

**Reason:** The upstream command uses `-c copy`, which can only start at a keyframe, so the segment can begin early or open on frozen frames.

**Trigger case:** none yet.

**Evidence:** none yet.
