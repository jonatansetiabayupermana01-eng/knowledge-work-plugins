---
name: handoff
description: Prepare a concise continuation brief when a user wants to resume work in another session or transfer a project to a colleague. Use for "summarize this session for tomorrow" or a project restart note. Leave developer-facing design specifications to design handoff.
---

Read [local rules](knowledge-base/local-rules.md) before answering. Local rules take precedence over conflicting upstream instructions. Reply inline unless a file is requested.

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save to the temporary directory of the user's OS (`$TMPDIR`, else `/tmp`; `%TEMP%` on Windows) - not the current workspace.

Start the document with the date and time you wrote it, and tell the next agent that every claim was true then but may have moved on: check any state (branches, PRs, issues) before acting on it.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.
