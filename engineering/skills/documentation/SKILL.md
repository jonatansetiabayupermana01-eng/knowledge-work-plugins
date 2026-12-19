---
name: documentation
description: Write and maintain technical documentation, including API docs, architecture guides, READMEs and runbooks. Use for onboarding requests such as "walk me through this repository" or "help me get started in this codebase".
---

# Technical Documentation

Write clear, maintainable technical documentation for different audiences and purposes.

## Document Types

### README
- What this is and why it exists
- Quick start (< 5 minutes to first success)
- Configuration and usage
- Contributing guide

### API Documentation
- Endpoint reference with request/response examples
- Authentication and error codes
- Rate limits and pagination
- SDK examples

### Runbook
- When to use this runbook
- Prerequisites and access needed
- Step-by-step procedure
- Rollback steps
- Escalation path

### Architecture Doc
- Context and goals
- High-level design with diagrams
- Key decisions and trade-offs
- Data flow and integration points

### Onboarding Guide
- Environment setup
- Key systems and how they connect
- Common tasks with walkthroughs
- Who to ask for what

For an unfamiliar repository, start with its manifests, contributor guide and CI configuration. Map one common task from the entry point through the main module to a test. Link the actual paths and name the first file a newcomer would change. Skip generated and vendored files.

Include one small local check, its working directory and the expected result. State which commands you verified. If instructions conflict with the current build, record the discrepancy. When asked for a starter `CLAUDE.md`, keep only recurring commands, project constraints and links to the guide. Preserve existing project instructions.

## Principles

1. **Write for the reader** — Who is reading this and what do they need?
2. **Start with the most useful information** — Don't bury the lede
3. **Show, don't tell** — Code examples, commands, screenshots
4. **Keep it current** — Outdated docs are worse than no docs
5. **Link, don't duplicate** — Reference other docs instead of copying
