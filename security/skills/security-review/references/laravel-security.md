# Laravel review notes

Trace route middleware, authenticated guard, model binding and the policy or gate responsible for the operation. Verify resource ownership and tenant selection independently of the route identifier. Inspect Form Request authorization and the validated fields actually passed to Eloquent. Check mass assignment rules separately from input validation.

For browser sessions, review CSRF middleware coverage, cookie policy and session lifecycle. Check Blade escaping, any raw HTML, query bindings, storage visibility and queued work. Confirm debug output is disabled in production and configuration caches reflect the intended environment.

For a profile edit, verify in a local fixture that permitted fields change while server-owned role and tenant fields remain unchanged. Confirm denied edits produce no follow-up job or notification.
