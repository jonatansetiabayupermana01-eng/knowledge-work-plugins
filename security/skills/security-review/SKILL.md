---
name: security-review
description: Perform a focused defensive review of application authorization, session handling, sensitive data flows and input boundaries in supplied code or designs. Use for explicit application security reviews. Leave general PR review, MCP selectors and agent tool isolation to their respective workflows.
---

# Application security review

Start from the requested operation, intended users and data it may change or disclose. Review authorized code, documentation and test evidence. Keep secrets and personal data out of reports. Use synthetic local fixtures for proposed tests. Do not probe live services.

## Trace the operation

1. Follow input through the route, authentication, authorization, validation, storage and response. Check that the server enforces access to the specific object and tenant. Include alternate paths such as exports and queued work.
2. Check accepted fields, size and type constraints, parameter binding for queries, and output encoding for the rendering context. Confirm files are served only through the intended access policy.
3. Identify how credentials arrive. Check session expiry, logout, cookie handling and protection of browser requests that automatically carry credentials. Evaluate cross-origin access separately.
4. Trace secrets and sensitive records through errors, logs, backups and background tasks. Distinguish observed disclosure from a missing configuration or unknown deployment setting.

Load only the framework notes that match the project. Verify behavior against the installed version and effective configuration.

- [Django](references/django-security.md)
- [Laravel](references/laravel-security.md)
- [Spring Boot](references/springboot-security.md)

## Example and evidence

For a private invoice export, use synthetic accounts for the owner, a different tenant and an unauthenticated visitor. Check that only an authorized owner receives the file under the example policy. Verify that denied requests also create no queued export or public download link.

Return prioritized findings with the affected operation, cited code or setting, expected policy, observed behavior, practical impact, minimal correction and regression check. Label missing evidence explicitly and distinguish proposed tests from executed checks.
