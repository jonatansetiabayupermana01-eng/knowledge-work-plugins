# Laravel checks

Read when the project uses Laravel.

Summarized from ECC `laravel-security` (MIT, pinned 5c9d7b2), which this skill absorbed on 2026-12-22. No failure has been recorded yet, so this entry is ranked Needs a case.

**Type:** checklist

- **Production config:** `APP_DEBUG=false`, `APP_KEY` set, HTTPS forced, `.env` ignored by Git with only `.env.example` committed, required config keys checked at boot.
- **Authentication:** Sanctum or Passport with token abilities or scopes; built-in hashing (bcrypt or Argon2); `$request->session()->regenerate()` after login.
- **Authorization:** Gates and Policies for every model action, `authorize()` in controllers or `can:` middleware on routes.
- **Eloquent:** explicit `$fillable`, never `$guarded = []`; no `$request->all()` into `create` or `update`; query builder bindings, never raw string concatenation; hide sensitive attributes with `$hidden`.
- **CSRF and XSS:** `@csrf` on state-changing forms, exclusions only for verified webhooks; Blade `{{ }}` escaping, `{!! !!}` only for sanitized HTML; `@json` for data passed to JavaScript.
- **Validation:** FormRequest classes with specific rules.
- **API:** rate limiting on auth and API routes; CORS limited to known origins.
- **Uploads:** validate MIME type, size and dimensions; store on a private disk and serve through a controller that checks access.
- **Dependencies and secrets:** `composer audit` in CI, lock file committed, `composer update` run deliberately and never in deployment; secrets from a secret manager in production.
- **Queues and logs:** queued jobs re-check authorization for the records they touch; log auth failures and role changes without secrets.

**Evidence:** none yet.
