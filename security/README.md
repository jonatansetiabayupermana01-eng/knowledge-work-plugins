# Security

Review application safeguards, agent permissions and MCP dependencies defensively.

Use the skills independently. External services or renderers are optional for planning and may be required to verify a real artifact. No tools are installed by this plugin.

## Installation

Run from the marketplace root.

```bash
claude plugin marketplace add .
claude plugin install security@work-plugins
```

## Skill guide

| Skill | When to use it |
|---|---|
| [agent-security-hardening](skills/agent-security-hardening/SKILL.md) | Review permission boundaries for AI applications that consume untrusted documents, use tools, access credentials or share workspace storage. |
| [mcp-dependency-review](skills/mcp-dependency-review/SKILL.md) | Statically inspect MCP server configuration for mutable npm, Python and container references, package selection ambiguity and missing integrity evidence. |
| [security-review](skills/security-review/SKILL.md) | Security review checklist and patterns for adding authentication, handling user input, managing secrets, creating API endpoints, or implementing payment and sensitive features. |
| [django-security](skills/django-security/SKILL.md) | Django security best practices, authentication, authorization, CSRF protection, SQL injection prevention, XSS prevention, and secure deployment configurations. |
| [laravel-security](skills/laravel-security/SKILL.md) | Laravel security best practices — authentication, authorization, Eloquent safety, CSRF, XSS prevention, API security, and secure deployment configurations. |
| [springboot-security](skills/springboot-security/SKILL.md) | Spring Security best practices for authn/authz, validation, CSRF, secrets, headers, rate limiting, and dependency security in Java Spring Boot services. |

See [source credits](THIRD-PARTY-NOTICES.md).
