# Django checks

Read when the project uses Django or Django REST Framework.

Summarized from ECC `django-security` (MIT, pinned 5c9d7b2), which this skill absorbed on 2026-12-22. No failure has been recorded yet, so this entry is ranked Needs a case.

**Type:** checklist

- **Production settings:** `DEBUG = False`, explicit `ALLOWED_HOSTS`, `SECRET_KEY` from the environment, HTTPS redirect, HSTS, secure and HTTP-only session cookies, secure CSRF cookie, all password validators enabled.
- **Access:** custom user model set before the first migration; permission checks on every view and DRF viewset, including object-level permissions for owned records; role checks in one mixin or permission class, not repeated inline.
- **Queries:** the ORM, `Q` objects and parameterized `raw()` only; never interpolate request data into SQL or `extra()`.
- **Templates:** keep auto-escaping on; never apply `|safe` or `mark_safe` to user input; build HTML with `format_html`.
- **CSRF:** leave the middleware on; `csrf_exempt` only for endpoints with another proof of origin, such as a signed webhook.
- **Uploads:** check extension, content type and size; store outside the app server or on a separate media domain; never serve uploads from the code directory.
- **APIs:** DRF authentication and permission classes set by default, throttling on login and expensive endpoints, CORS limited to known origins.
- **Operations:** security events logged without secrets; Django and dependencies kept current, `python manage.py check --deploy` clean.

**Evidence:** none yet.
