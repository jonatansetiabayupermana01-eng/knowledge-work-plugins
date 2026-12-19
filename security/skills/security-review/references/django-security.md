# Django review notes

Trace the view or viewset to the queryset that selects the object. Verify tenant scoping in list, detail and export paths. Inspect serializer or form field allowlists and server assignment of ownership. Check permission enforcement again in background work that accesses private records.

For session-based forms, inspect CSRF middleware, tokens and any exemptions. Confirm template autoescaping remains appropriate for the output context. Review raw SQL parameter binding and storage access for uploaded files. Inspect production debug settings, host restrictions, secure cookie configuration and proxy trust without displaying secrets.

Test two synthetic tenants with similar record names. Confirm filtering, detail access and exported rows all obey the same ownership rules. A filtered list alone gives no evidence about direct file access.
