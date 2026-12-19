# AI Engineering

Design LLM evaluations, compare recorded trials and trace application failures using supplied evidence.

Use the skills independently. External services or renderers are optional for planning and may be required to verify a real artifact. No tools are installed by this plugin.

## Installation

Run from the marketplace root.

```bash
claude plugin marketplace add .
claude plugin install ai-engineering@knowledge-work-plugins
```

## Skill guide

| Skill | When to use it |
|---|---|
| [agent-architecture-audit](skills/agent-architecture-audit/SKILL.md) | Diagnose why an LLM application's behavior differs between a direct model call and the deployed application. |
| [agent-eval](skills/agent-eval/SKILL.md) | Compare recorded agent, prompt or skill trials on matched tasks for correctness, cost, tokens, latency and consistency. |
| [eval-harness](skills/eval-harness/SKILL.md) | Design evaluation cases, graders and acceptance criteria for LLM features, prompts or skills. |

See [source credits](THIRD-PARTY-NOTICES.md).
