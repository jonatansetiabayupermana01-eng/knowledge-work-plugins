# Reviewing a plan without changing state

Read when reviewing a plan with replacements, moves or a state lock.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Analysis authorizes no state change

**Type:** rule

**Rule:** A request to review or explain does not authorize applying a plan, importing resources, unlocking state or changing a backend. If a lock blocks work, identify its owner and active operation before proposing recovery, and prefer a redacted plan excerpt to raw state.

**Reason:** SKILL.md > Safe Workflow and CI stops before `apply` and `destroy`, but SKILL.md > Debugging suggests `force-unlock` and `import` without asking first.

**Trigger case:** none yet.

**Evidence:** none yet.

## Replacements and moves

**Type:** example

**Rule:** For each planned replacement, name the attribute forcing it and the expected interruption, and say what happens to persistent storage. Use a `moved` block only when the old and new addresses are the same object with equivalent inputs on a compatible tool version; it cannot fix an incompatible provider change. A passing `validate` says nothing about live resources, so read a fresh plan from the intended environment.

**Reason:** SKILL.md > Refactoring Without Destroying shows `moved` for a renamed resource but not when it does not apply.

```hcl
moved {
  from = module.reports
  to   = module.analytics
}
```

This assumes the module call was renamed with equivalent inputs; if instances differ, get the full address mapping first.

**Trigger case:** none yet.

**Evidence:** none yet.
