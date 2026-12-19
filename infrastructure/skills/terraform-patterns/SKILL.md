---
name: terraform-patterns
description: Review Terraform or OpenTofu modules, backend boundaries, state drift, provider changes and planned resource replacements. Use when interpreting infrastructure-as-code changes before apply.
---

# Infrastructure as code

Identify the root module, tool and version, target account, region, environment, backend key and expected change. Treat plans, state and variable files as sensitive. Prefer a redacted plan excerpt to raw state. An analysis request does not authorize applying a plan, importing resources, unlocking state or changing a backend.

## Review sequence

1. Compare provider constraints and the dependency lock with the last approved revision. Check module source versions separately. Confirm production and test credentials and state have distinct scopes.
2. Check backend access, encryption, recovery copies and the locking mechanism supported by the selected backend. If a lock blocks work, identify its owner and active operation before proposing recovery.
3. Map each add, update, move, replace or destroy to the intended resource and its dependents. Explain unresolved values, drift and effects on persistent storage. For replacement, identify the field forcing it and the expected interruption.
4. Separate address changes from infrastructure changes. For a rename of the same managed object on a compatible tool version, consider a declarative move.

```hcl
moved {
  from = module.reports
  to   = module.analytics
}
```

This example assumes the old module call was renamed to the new address with equivalent inputs. A move cannot resolve an incompatible provider change. If an address maps to a different object or the old and new module instances differ, obtain the full mapping before proposing a move.

## Evidence to return

Show the old and new addresses, expected action, action actually reported and evidence needed for unresolved risks. For trusted, initialized projects use formatting and validation checks appropriate to the project. Inspect a fresh plan from the intended environment for unexpected replacements and deletions. A successful syntax check alone cannot establish the effect on live resources.
