# Gestures and sequences

- Define axis, activation threshold, bounds, release behavior and cancellation. Test deliberate drags against ordinary scrolls on a touch device. Preserve page scrolling on the unused axis.
- For reorder, track the item by stable ID. Keep a preview while dragging and commit the new order once on drop. On cancellation restore the original order. Provide visible move-up and move-down controls that work with a click, tap or keyboard. Announce the new position.
- If a sheet can be dismissed by swiping, provide a close button. Verify short drags snap back and a second gesture can interrupt settling. Bypass spring travel when motion is reduced.
- In a React sequence, keep per-frame movement outside application state where possible. Cancel timers and animation handles during cleanup. Ignore completion callbacks from interrupted runs. Pause decorative loops when the page is hidden.

Example check: move item B ahead of A with the alternative controls. Verify the same stored order as a drag, then cancel another drag and confirm the saved order stays unchanged.
