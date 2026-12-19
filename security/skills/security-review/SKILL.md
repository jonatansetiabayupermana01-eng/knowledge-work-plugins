---
name: security-review
description: Review supplied application code or designs for access control, input validation, embedded secrets, rate limiting and dependency risks. Use for defensive application reviews, including Django, Laravel and Spring Boot. Use mcp-dependency-review for MCP configuration.
---

# Application security review

Start from the requested operation, intended users and data it may change or disclose. Review authorized code, documentation and test evidence. Keep secrets and personal data out of reports. Use synthetic local fixtures for proposed tests. Do not probe live services.

## Trace the operation

1. Follow input through the route, authentication, authorization, validation, storage and response. Check that the server enforces access to the specific object and tenant. Include alternate paths such as exports and queued work.
2. Check accepted fields, size and type constraints, parameter binding for queries, and output encoding for the rendering context. Confirm files are served only through the intended access policy.
3. Identify how credentials arrive. Check session expiry, logout, cookie handling and protection of browser requests that automatically carry credentials. Evaluate cross-origin access separately.
4. Trace secrets and sensitive records through errors, logs, backups and background tasks. Distinguish observed disclosure from a missing configuration or unknown deployment setting.

## Check application safeguards

- **Embedded secrets.** Inspect supplied code, configuration, fixtures and build files for hardcoded credentials or fallback keys. Distinguish example values from suspected live material without using a credential. Cite only the file and setting. Recommend revocation and rotation for exposed keys, then verify that the replacement comes from a managed secret source.
- **Rate limiting.** Check brute-force protections on sign-in and recovery, plus limits on expensive operations. Identify the enforcement point, account or client key, window and recovery behavior. In a local test with a fake clock, check the last allowed request, the first denial and recovery after expiry. Verify a denied request queues no work.
- **Application dependencies.** Compare direct and transitive versions in the resolved lockfile or deployed inventory with a dated audit or advisory. Record affected ranges, deployment scope, fixed versions and remaining uncertainty. Propose a targeted update and regression check. If the inventory or audit is missing, mark coverage unverified.

Load only the framework notes that match the project. Verify behavior against the installed version and effective configuration.

- [Django](references/django-security.md)
- [Laravel](references/laravel-security.md)
- [Spring Boot](references/springboot-security.md)

## Example and evidence

For a private invoice export, use synthetic accounts for the owner, a different tenant and an unauthenticated visitor. Check that only an authorized owner receives the file under the example policy. Verify that denied requests also create no queued export or public download link.

Return prioritized findings with the affected operation, cited code or setting, expected policy, observed behavior, practical impact, minimal correction and regression check. Label missing evidence explicitly and distinguish proposed tests from executed checks.
