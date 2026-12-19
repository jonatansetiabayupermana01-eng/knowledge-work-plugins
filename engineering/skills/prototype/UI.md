# Compare UI alternatives

Use the same realistic fixture, page surroundings and task across variants. Change information hierarchy or interaction, holding unrelated styling stable. For a long list of invoices, compare a sortable table with an adjacent detail pane against a grouped queue with inline actions.

In a development-only view, switch variants with a labeled keyboard-accessible control. A query parameter such as `?variant=b` lets someone revisit the same state. Preserve unrelated parameters, handle invalid choices and keep the controls outside the product UI. Exclude the variants and controls from production builds.

Check the user's main action at narrow and wide widths. Record which option makes that action easier, where it fails and which judgment still requires user input. For underlying state changes, see [logic walkthrough](LOGIC.md).
