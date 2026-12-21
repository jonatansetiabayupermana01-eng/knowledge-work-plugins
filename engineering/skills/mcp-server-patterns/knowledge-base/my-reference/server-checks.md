# Stdout, caller access and client checks

Read when writing a stdio server, defining a tool's input and access, or checking a server with a client.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Keep stdout for protocol messages

**Type:** rule

**Rule:** In a stdio server, write only protocol messages to standard output and send sanitized diagnostics to standard error.

**Reason:** SKILL.md > Connecting with stdio does not say this. A stray log line on standard output corrupts the message stream, and the client then shows no tools.

**Trigger case:** none yet.

**Evidence:** none yet.

## Scope each tool to the caller

**Type:** example

**Rule:** Derive access from the authenticated caller, bound every input, reject unexpected fields, and set a timeout per operation. Test that another tenant gets no data and that errors carry no credentials or internal traces.

**Reason:** SKILL.md > Best Practices asks for input schemas but not for tenant checks, bounds or timeouts.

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

The pattern assumes IDs use ASCII letters, digits, `_` or `-`; match the real format.

**Trigger case:** none yet.

**Evidence:** none yet.

## Check through a real client

**Type:** rule

**Rule:** With the project's test client, run initialization, discovery, a valid call and a deliberate error, and report which client versions were not checked.

**Reason:** Registration that compiles can still be invisible to a client; only discovery shows it.

**Trigger case:** none yet.

**Evidence:** none yet.
