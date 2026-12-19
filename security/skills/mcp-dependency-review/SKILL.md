---
name: mcp-dependency-review
description: Statically inspect MCP server configuration for mutable npm, Python and container references, package selection ambiguity and missing integrity evidence. Use before approving .mcp.json, .vscode/mcp.json or another workspace MCP configuration.
---

# MCP dependency review

Stay within the named configuration or workspace. Read JSON or text only. Never launch a server, execute embedded arguments, contact a registry, install packages or print environment values and authorization headers during this review.

## Identify the selected artifact

For each server, separate the runner, options, package selectors, executable and application arguments. A package may appear in a flag value. In the illustrative argument list below, the selected package is `example-tools@latest` and `tool-server` is the executable.

```json
["--package", "example-tools@latest", "tool-server"]
```

For a container, locate the image after accounting for option values such as volumes and environment settings. For wrappers, variables, VCS sources, URLs or local scripts whose artifact cannot be established, mark the source for manual review. Preserve the server name and the field containing the selector.

| Direct selector | Assessment |
|---|---|
| Bare npm or Python name, npm distribution tag, container tag without digest | Mutable |
| npm range, Python inequality or wildcard such as `==1.*` | Multiple versions permitted |
| Exact npm release or exact Python release such as `==1.2.3` | Direct version specified |
| Image with well-formed SHA-256 digest of 64 hexadecimal digits | Direct content digest specified |

An HTTPS endpoint alone has no local package selector. Record it separately as a remote service with unverified upstream version. If parsing fails, record the file and error location without reproducing the sensitive line.

For scoped npm packages, the initial @ belongs to the scope. An exact version or digest cannot establish provenance or the integrity of transitive dependencies. A mutable selector is evidence of possible drift, not proof of compromise.

## Report

List file, server, field, redacted selector, classification, remaining uncertainty and recommended control. Recommend a reviewed version or digest from trusted project records. Never fabricate a replacement. Verify the revised configuration by reclassifying every selector, including package-valued options.
