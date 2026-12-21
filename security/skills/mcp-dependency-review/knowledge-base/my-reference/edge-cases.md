# Remote servers, parse errors and rechecks

Read when a server uses a remote URL, a file does not parse, or a fix needs rechecking.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Cases the classification table leaves out

**Type:** rule

**Rule:** A server configured only by an HTTPS endpoint has no local selector; list it apart as a remote service whose upstream version is unverified. If a file fails to parse, report the file and error location without reproducing the line, which may hold a secret. After a fix, reclassify every selector, package-valued options included.

**Reason:** SKILL.md > Static Classification Rules covers package runners and images only, and SKILL.md > 2. Parse without executing does not say how to report a file that cannot be parsed.

**Trigger case:** none yet.

**Evidence:** none yet.
