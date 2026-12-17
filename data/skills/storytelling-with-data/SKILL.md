---
name: storytelling-with-data
description: Turn validated findings into audience-facing charts, slides, reports and dashboard summaries. Use for data stories, visual redesign and critique. Skip raw exploration, SQL and routine monitoring unless communication is requested.
---

# Storytelling with Data

Use the reader's language and medium. Keep planning private. Reuse supplied evidence, filters and code. With Anthropic Data, let analyze establish evidence and create-viz or data-visualization render it when available. Work independently otherwise.

1. Identify the reader's comparison and decision. Ask only when missing context materially affects the result. For visuals, read [Design decisions](references/design-decisions.md). Reuse the project's palette or derive editable defaults by meaning.
2. Check unit, population, period, denominator, duplicates and missingness. Recompute claims before rounding. Compare equal elapsed periods. Use percentage points for rate differences. Relative change from zero is undefined. Test whether segment weights, exposure or uncertainty reverse the story. Narrow unsupported claims. Never invent missing evidence.
3. Lead with one short, supported finding. Place decisive evidence and any qualification beside it. Separate proposed action from measured results. Let labels carry the numbers. Label authorized simulations on every view.
4. For trends, preserve reversals and gaps. Label the first and last comparable observations with dates and values. Distinguish projections, label the final estimate and supplied bounds, and state when a target remains uncertain. Use stable series keys and redundant cues such as circles, triangles or squares for scatter groups.
5. Render related views from shared data and styles. Check them together at thumbnail and delivery size, in grayscale and after sorting or filtering. Correct overlaps and recheck. Report only observed tests and feedback.

## Read relevant sections on demand

- [Context](references/context.md) for ambiguous briefs or handoffs.
- [Narrative](references/storytelling.md) for competing signals and attribution.
- [Chart refinement](references/chart-refinement.md) for time, distributions and multivariate comparisons.
- [Visual design](references/visual-design.md) for hierarchy, accessibility and density.
- [Presentation](references/presentation.md) for slides or multiple media.
- [Dashboard to story](references/dashboard-to-story.md) for filters or recurring updates.
- [Evaluation](references/evaluation.md) for critique or export review. See `python scripts/check_export.py --help` for optional PDF and PNG checks.

Keep third-party branding out of deliverables.
