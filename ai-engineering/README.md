# Ai Engineering

Design LLM evaluations, compare recorded trials and trace application failures using supplied evidence.

Use the skills independently. External services or renderers are optional for planning and may be required to verify a real artifact. No tools are installed by this plugin.

## Changes in this fork

- **[agent-architecture-audit](skills/agent-architecture-audit/SKILL.md)** (adapted) — Diagnose why an LLM application's behavior differs between a direct model call and the deployed application. Trace existing redacted evidence through prompts, retrieval, tools, retries and rendering.
- **[agent-eval](skills/agent-eval/SKILL.md)** (adapted) — Compare recorded agent, prompt or skill trials on matched tasks for correctness, cost, tokens, latency and consistency. Use existing results. Leave rubric design to eval-harness and training audits to validate-model.
- **[eval-harness](skills/eval-harness/SKILL.md)** (adapted) — Design evaluation cases, graders and acceptance criteria for LLM features, prompts or skills. Use for new capabilities, regression suites and reliability questions. For results already collected, use agent-eval.

See [source credits](THIRD-PARTY-NOTICES.md).
