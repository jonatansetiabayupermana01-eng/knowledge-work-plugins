# Getting the content right before animating

Read when a scene shows formulas, data or measured values.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Check the math, the setup and the render

**Type:** example

**Rule:** Validate formulas, units, scale and source data before animating, and label illustrative values. Check the installed Manim edition, fonts and any TeX packages, and use plain `Text` when TeX is not needed. After the preview, confirm the shapes match the data and labels stay legible at a reduced size; if rendering is unavailable, say the scene is unrendered.

**Reason:** SKILL.md > Workflow plans scenes and renders a smoke test but never checks that the drawn values are correct.

Manim Community scene showing a residual from a prediction of 2 to an observation of 3; preview with `manim -ql example.py Residual`.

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

**Trigger case:** none yet.

**Evidence:** none yet.
