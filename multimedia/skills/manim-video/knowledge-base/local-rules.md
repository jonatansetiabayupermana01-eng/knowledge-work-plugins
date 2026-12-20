# Local rules: manim-video

This file keeps the fork's own version of this skill, used until 2026-12-20. SKILL.md now carries the upstream text from ECC (MIT). These rules add to that text. Where the two differ, follow these rules.

## Animate a technical explanation

Identify the single idea the audience should retain. For each beat, record the starting state, change, annotation and time needed to understand it. Validate formulas, units, scale and source data before animation. Label illustrative values.

Check the installed Manim edition and renderer. Use a project environment with Manim Community for the example below. Verify local fonts and any required TeX packages. Use plain Text for labels when TeX is unnecessary. Keep object positions anchored to common axes and preserve visual identity through transitions.

### Example scene

Save in a fresh file named `example.py`. Reveal the vertical residual from a prediction of 2 to an observation of 3 at the same input.

```python
from manim import Axes, Create, DashedLine, Dot, FadeIn, Scene, Text, LEFT, BLUE, YELLOW

class Residual(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 4, 1], y_range=[0, 4, 1],
                    x_length=6, y_length=5, tips=False)
        line = axes.plot(lambda x: x, x_range=[0, 4], color=BLUE)
        predicted = axes.c2p(2, 2)
        observed = axes.c2p(2, 3)
        gap = DashedLine(predicted, observed, color=YELLOW)
        self.play(Create(axes), Create(line))
        self.play(FadeIn(Dot(observed)), Create(gap))
        self.play(FadeIn(Text("3 − 2 = 1", font_size=30).next_to(gap, LEFT)))
        self.wait(2)
```

Render a preview with `manim -ql example.py Residual`. Confirm the line and gap match the data, inspect label bounds, and check the final hold before rendering at the requested quality. Test a reduced-size frame for legibility. Provide editable scene code, any required local assets and the verified output path. If rendering is unavailable, state that the scene is unrendered.
