---
name: prototype
description: Build a disposable interactive experiment to answer a specific question about business logic, state transitions or a UI layout. Use for "let me try this flow" or "compare these layouts" before committing to production code. Deliver a runnable demo and a scenario to try.
---

# Prototype one decision

State the question, what the user will try and what observation would resolve it. Choose the smallest experiment that can distinguish the options.

- For a state model or rule, use the [logic walkthrough](LOGIC.md).
- For layout, navigation or visual hierarchy, use the [UI comparison](UI.md).

Use synthetic data by default, keep changes in memory and label the experiment clearly. Isolate production actions, external writes and real credentials. If persistence is the question, use disposable test data in a separate store.

Exercise a normal case and the uncertain case. Give the user the file or local run instructions, the steps to repeat and any observations made. Clearly distinguish a proposed choice from one the user has made. Keep the prototype separate from release code and describe the tests needed before implementing the chosen behavior.

## Local limits and replay

Do not write to external systems, publish, create branches or commit unless explicitly requested. Use the local [state walkthrough](LOGIC.md) and reset to a fresh order before each sequence. Try Pay → Cancel, Pay → Dispatch → Cancel, and Cancel → Cancel. Record rejected transitions and any repeated effects.
