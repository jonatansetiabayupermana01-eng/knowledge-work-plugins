# Python review

Start with the project's supported Python version, current type checker, conventions and caller behavior.

- Check mutable defaults for shared state across calls. Confirm two successive operations stay independent.
- Distinguish absent values from valid zero, false or empty inputs. For example, `limit or 50` silently replaces an explicit zero. If only absence triggers a default, use `50 if limit is None else limit`.
- Catch expected exceptions narrowly, preserve their cause when translating errors and check that failures cannot silently become successful empty results.
- Check file and connection lifetimes on early return or failure. A generator over a file closed before iteration will fail when consumed.
- Treat type hints as documentation and static checks. Validate inputs crossing external boundaries.

Cite a failing input or a contract violation for each issue. Keep style preferences separate.
