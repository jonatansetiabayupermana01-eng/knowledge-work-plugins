# Security

Review application safeguards, agent permissions and MCP dependencies defensively.

Use the skills independently. External services or renderers are optional for planning and may be required to verify a real artifact. No tools are installed by this plugin.

## Changes in this fork

- **[agent-security-hardening](skills/agent-security-hardening/SKILL.md)** (adapted) — Review permission boundaries for AI applications that consume untrusted documents, use tools, access credentials or share workspace storage. Use for defensive agent runtime design and isolation checks.
- **[mcp-dependency-review](skills/mcp-dependency-review/SKILL.md)** (adapted) — Statically inspect MCP server configuration for mutable npm, Python and container references, package selection ambiguity and missing integrity evidence. Use before approving a workspace MCP configuration.
- **[security-review](skills/security-review/SKILL.md)** (adapted) — Perform a focused defensive review of application authorization, session handling, sensitive data flows and input boundaries in supplied code or designs. Use for explicit application security reviews. Leave general PR review, MCP selectors and agent tool isolation to their respective workflows.

See [source credits](THIRD-PARTY-NOTICES.md).
