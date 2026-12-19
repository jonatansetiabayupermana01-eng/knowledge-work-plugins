# Component motion

| Case | Transition | Interrupt and verify |
|---|---|---|
| Dialog | Open from the trigger with a short fade. Move focus into the open dialog. | Close during entry. Restore focus to a valid control and disable interaction with the exiting layer. |
| List | Use stable item identities. Animate only changed rows and preserve scroll position. | Apply a second update before the first settles. Verify final order, selection and focus. |
| Loading | Keep the container size stable and label the pending operation. | On completion or error, stop the indicator immediately and expose the result to assistive technology. |

For React, drive visibility from state. Keep the presence boundary mounted if the existing library needs it to play an exit. Use persistent data IDs as keys. Guard stale completion handlers so a closing animation cannot erase a reopened panel. In server-rendered apps, read browser preferences on the client or use a CSS media query.

Apply transitions only to intended properties. As a local example, use the project's short duration for a button and remove that transition under reduced motion.

```css
@media (prefers-reduced-motion: no-preference) {
  .save-button { transition: background-color var(--duration-short, 120ms) ease-out; }
}
```
