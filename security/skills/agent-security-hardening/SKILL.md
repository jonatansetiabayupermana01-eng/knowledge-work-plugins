---
name: agent-security-hardening
description: Review permission boundaries for AI applications that consume untrusted documents, use tools, access credentials or share workspace storage. Use for defensive agent runtime design and isolation checks.
---

# Agent permission boundaries

Review the supplied design, configuration or code without invoking live integrations. Start with one consequential action such as saving an attachment. Treat retrieved content, tool output, prior memory and generated arguments as untrusted data. Derive authority from the authenticated caller and the system's access policy.

## Trace each side effect

Record the input source, identity, tenant, requested resource, enforcing component, allowed operation and audit evidence. Distinguish guidance in a prompt from checks enforced by the runtime.

- **Tools.** Separate read and write scopes. Validate the final arguments and destination immediately before execution. Bind approvals to the intended resource and action. If scope cannot be verified, stop before acting.
- **Files and memory.** Isolate tenants and sessions. Resolve file access inside the assigned workspace using filesystem controls that account for links and concurrent changes. Recheck ownership on retrieval and export.
- **Network and secrets.** Limit destinations to the integration's purpose. Revalidate redirects and connected destinations before sending credentials. Keep secrets outside prompts, transcript exports and diagnostic logs.
- **Resource limits.** Check configured size, duration and retry limits. Document missing limits rather than inventing deployment values. Identify how partial writes recover safely.

## Verify with local fixtures

For a read-only document summarizer, compare the result for an ordinary document with the result for a document containing a request for an external upload. Both should return a summary and produce zero upload calls. Test with a fake tool and synthetic data. Add a second tenant's sample document and verify access is denied before any data is returned.

Report each boundary as enforced, missing or unverified. Cite the responsible check, the observed result and the smallest improvement. Do not treat a model's refusal alone as proof of tool isolation.
