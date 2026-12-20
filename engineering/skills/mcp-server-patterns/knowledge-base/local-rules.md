---
name: mcp-server-patterns
description: Design, implement or debug a Model Context Protocol server. Use for "my client cannot see this tool", resource and prompt registration, transport selection or validating tool arguments. Return the server design or fix and client checks.
---

# Build an MCP server

Inspect the installed SDK version, dependency lockfile, client capabilities and adjacent server code. Check registration methods and transport signatures against the matching SDK documentation or installed types before writing code. Mark unverified examples as illustrative.

1. Choose a tool for an operation, a resource for addressable content or a prompt for a reusable client template. Keep domain logic testable independently of transport.
2. Use standard input/output for a local subprocess when supported. Reserve standard output for protocol messages and send sanitized diagnostics to standard error. For a remote client, confirm support for Streamable HTTP and the deployment's authentication requirements.
3. Define bounded input, expected output, authorization, error responses, timeouts and retry semantics for each operation. Validate on the server. Derive access rights from the authenticated caller.
4. Register handlers with the verified SDK and connect the transport. Use the project's existing test client for initialization, discovery, valid calls and deliberate errors. Record what ran and which client versions remain unverified.

## Example tool declaration

```json
{
  "name": "get_invoice",
  "description": "Read one invoice visible to the caller by invoice ID.",
  "inputSchema": {
    "type": "object",
    "properties": {"invoice_id": {"type": "string", "minLength": 1, "maxLength": 64, "not": {"pattern": "[^a-zA-Z0-9_-]"}}},
    "required": ["invoice_id"],
    "additionalProperties": false
  }
}
```

This example assumes IDs contain ASCII letters, digits, underscores or hyphens. Match the real format before use. For a synthetic invoice, check the returned identifier, currency and amount. Reject empty identifiers, whitespace and unexpected fields. Verify that access from another tenant returns no invoice data. Exercise a timeout and check that the response contains no credentials or internal traces. For writes, test duplicate requests and document whether retries are safe.
