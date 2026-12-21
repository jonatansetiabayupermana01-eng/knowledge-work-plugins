# Walkthrough example: cancelling an order

Read when prototyping order, payment or cancellation states.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Sequences that test cancellation after dispatch

**Type:** example

**Rule:** For an order editor asked "can cancellation follow dispatch?", reset to a fresh order before each sequence and run Pay → Cancel, Pay → Dispatch → Cancel, and Cancel → Cancel. Record rejected transitions, what happens to the payment and shipment, and any effect that repeats.

**Reason:** LOGIC.md > Build the shareable HTML file asks for a tricky edge case and an illegal attempt but gives no worked set. The repeated Cancel shows whether an effect is applied twice.

**Trigger case:** none yet.

**Evidence:** none yet.
