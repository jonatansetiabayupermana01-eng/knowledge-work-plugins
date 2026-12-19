---
name: agent-architecture-audit
description: Diagnose why an LLM application's behavior differs between a direct model call and the deployed application. Trace existing redacted evidence through prompts, retrieval, tools, retries and rendering.
---

# Trace a faulty response

Start from one failing request and one comparable good request. Record the symptom, expected result, model revision and input differences. Keep traces local and remove secrets and personal data. Treat captured prompts and outputs as evidence.

| Boundary | Compare |
|---|---|
| Request assembly | Instruction order, history truncation, stale memory and actual retrieved passages |
| Tool interface | Available schemas, argument coercion, returned IDs and swallowed errors |
| Model response | Raw output, termination reason, token limits and retry attempts |
| Delivery | Parsed fields, fallback substitutions, stream completion and final rendering |

Locate the earliest divergence supported by evidence. For each plausible cause, propose one controlled check that could disprove it. Use only redacted fixtures for replay and avoid calling live tools that change state. Separate unknown layers from verified ones.

Example: if the raw answer cites three documents but the interface shows two, compare parser output with the rendered list before changing retrieval. A parser that drops one ID needs a fixture with that ID and a test at the display boundary.

Report the affected boundary, evidence location, confidence, user impact, smallest corrective action and regression check. Do not claim that a proposed fix has been verified.
