# Test a state model

Create a self-contained HTML file when possible. Put the decision question at the top, followed by readable state fields, named actions and a reset button. Keep the state transition function independent of rendering. Expose both free exploration and repeatable example sequences. Explain rejected actions without mutating the state.

For an order editor, ask whether cancellation can follow dispatch. Try these sequences from a new order.

| Steps | Evidence |
|---|---|
| Pay, cancel | Record the resulting payment and order statuses. |
| Pay, dispatch, cancel | Show whether cancellation is allowed and what happens to the shipment. |
| Cancel, cancel | Show whether an effect is duplicated. |

If the requirements leave a transition undecided, present alternatives. Repeat the scenario from reset and confirm states are reproducible. For comparing layouts instead, see [UI comparison](UI.md).
