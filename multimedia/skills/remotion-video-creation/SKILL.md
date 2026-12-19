---
name: remotion-video-creation
description: Build or troubleshoot a React video using Remotion compositions, frame-based motion, timed captions, data-driven scenes and audio. Use for programmatic video work in a Remotion project.
---

# Compose a video in React

1. Inspect the project entry point, installed Remotion packages, renderer and available fonts. Reuse the existing composition registry. Confirm dimensions, frames per second, duration and audio timing. Keep version-specific APIs consistent with the installed packages.
2. Draft a timeline in frames. Convert each absolute time boundary once with `Math.round(seconds * fps)`. Treat each end frame as exclusive. Subtract adjacent boundaries for durations. If rounding collapses a cue to zero frames, merge it with its neighbor or retime it before rendering. Account for overlapping transitions when computing the final duration. Use a shared time origin for footage and captions.
3. Derive visual state from the current frame. Avoid wall-clock timers, mutable counters and unseeded randomness. Inside a Sequence the frame is relative to that sequence. Clamp ranges for values that must stay bounded.
4. Use local, licensed assets. Verify browser decoding, preload critical fonts, and resolve asynchronous data before rendering. Keep text inside safe margins. For animated charts, retain a consistent domain and verify the final frame against source values.

## Example title

In an existing Remotion project, add this component and register `TitleRoot` with the project's entry point or include its Composition in the existing root. At 30 fps the title fades in over the first half second and remains visible through frame 89.

```tsx
import { AbsoluteFill, Composition, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';

function Title() {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const opacity = interpolate(frame, [0, Math.max(1, Math.round(fps / 2))], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return (
    <AbsoluteFill style={{ backgroundColor: '#101820', justifyContent: 'center', alignItems: 'center' }}>
      <div style={{ opacity, color: '#ffffff', fontSize: 72 }}>From input to output</div>
    </AbsoluteFill>
  );
}

export function TitleRoot() {
  return <Composition id="Title" component={Title} durationInFrames={90}
    fps={30} width={1920} height={1080} />;
}
```

Check the opening, midpoint, last included frame and both sides of every cut. For this title, opacity must equal 0 at frame 0 and 1 at frames 15 and 89. Scrub backward to detect nondeterministic animation. Inspect subtitle wrapping and audio alignment after encoding. Return the composition ID, source, render command used, output and any unverified checks. If the runtime is unavailable, provide the code and state that rendering remains unverified.
