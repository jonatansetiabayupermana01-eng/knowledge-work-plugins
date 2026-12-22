# Spring Boot checks

Read when the project uses Spring Boot or Spring Security.

Summarized from ECC `springboot-security` (MIT, pinned 5c9d7b2), which this skill absorbed on 2026-12-22. No failure has been recorded yet, so this entry is ranked Needs a case.

**Type:** checklist

- **Authentication:** tokens validated for signature, issuer, audience and expiry; stateless APIs use a `SecurityFilterChain` without sessions.
- **Authorization:** deny by default in the filter chain; `@PreAuthorize` or equivalent on every sensitive method, including ownership checks for records.
- **Input:** Bean Validation (`@Valid`, constraint annotations) on request bodies and parameters.
- **SQL:** Spring Data methods, named parameters or `PreparedStatement`; never concatenate request data into JPQL or SQL.
- **Passwords:** `BCryptPasswordEncoder` or `DelegatingPasswordEncoder`, never plain or reversible storage.
- **CSRF:** keep it on for browser sessions with cookies; disable it only for stateless token APIs, and say why.
- **Secrets:** environment placeholders or a vault, never literal values in `application.yml`.
- **Headers and CORS:** security headers (CSP, frame options, content type options) configured; CORS limited to known origins and methods.
- **Rate limiting:** on login and expensive endpoints.
- **Dependencies:** scanned in CI (OWASP Dependency-Check or similar) and kept current.
- **Logging:** no tokens, passwords or personal data in logs.
- **Uploads:** size and content type limits, storage outside the web root.

**Evidence:** none yet.
