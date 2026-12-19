---
name: motion-design
description: Design or implement web interface motion for state changes, transitions, dragging, and gestures. Use for "animate this modal," "design drag-to-reorder," or a reduced-motion variant of a React interaction. Excludes editing video and producing standalone animation.
---

# Motion for interfaces

Name the start state, user action, end state and what motion should clarify. If it conveys no useful relationship, prefer an immediate change. Reuse the product's existing tokens and animation library.

1. Specify trigger, property, duration or spring behavior, cancellation and reduced-motion behavior. Use transform or opacity where they preserve layout and legibility. Avoid blocking input or hiding essential state behind animation.
2. For dialogs, list updates, loading and React transitions, see [component motion](references/components.md). For dragging, reordering or sequences, see [gestures](references/gestures.md).
3. Keep the initial render consistent with server output. Respect the user's reduced-motion preference, replace unnecessary travel with an immediate state change, and preserve the same content, focus and controls.
4. Check rapid reversals, interruption, touch and keyboard operation. Test with motion reduced and on a narrow screen. Inspect clipping, focus, layout shifts and dropped frames when runtime tools are available.

Deliver the requested interaction spec or implementation with a short check record. Mark device and runtime checks that remain untested.
