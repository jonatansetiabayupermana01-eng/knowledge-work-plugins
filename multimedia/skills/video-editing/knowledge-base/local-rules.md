---
name: video-editing
description: Edit existing footage, trim takes, combine clips, synchronize sound, add captions or reframe an interview or demo. Use when the main deliverable is an edit of source footage or a timecoded cut list.
---

# Edit footage

Preserve the original media. Work on local copies and keep intermediate exports separate. Check for FFmpeg and FFprobe, or use the available editor. Keep source footage private unless the user authorizes an external service.

## Build an edit plan

1. Identify the audience, duration, aspect ratio, intended platform, must-keep moments and delivery format. Check each clip's duration, rotation, dimensions, audio tracks, time base and frame rate.
2. Log source timecodes before cutting. Include the clip ID, in point, exclusive out point, purpose, audio choice and overlays. Mark uncertain transcript passages for listening. Keep statements in context.
3. Assemble the story before polishing. Check cuts around speech, movement and pauses. For mixed sources normalize dimensions, orientation, audio format and timing deliberately. For variable frame rate, use presentation timestamps to align captions.
4. Add supporting graphics and captions after timing stabilizes. Reframe around the subject, protect faces and labels, and check readability at playback size.

## Example cut

For a local clip with at least 20.5 seconds of video, extract eight seconds starting at 12.5 seconds. The stream mapping selects the first video excluding cover art, plus the first audio track if present. Check that these are the intended tracks. Use a fresh output path. Re-encode for precise cuts and inspect the result.

```sh
ffprobe -v error -show_streams -show_format -of json input.mp4
ffmpeg -n -v error -i input.mp4 -ss 12.5 -t 8 -map 0:V:0 -map '0:a:0?' -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart cut.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of json cut.mp4
```

This example assumes compatible SDR footage, even dimensions and available encoders. Choose settings appropriate to the source and destination.

Watch the opening, every cut and the final seconds. Listen for drift, abrupt edits and clipping. Verify orientation, captions, audio presence and delivered duration. Provide the export and edit decisions, or a timecoded edit plan with explicit rendering limitations when tools or files are missing.
