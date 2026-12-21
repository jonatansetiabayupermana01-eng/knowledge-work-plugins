# Patching, failure reasons and coverage

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Patch where the code looks the name up

**Type:** rule

**Rule:** Patch an external dependency at the name the code under test uses, for example `app.exports.requests` rather than `requests`, and feed it a documented or recorded response. Keep separate integration coverage for the real boundary.

**Reason:** SKILL.md > Mocking Functions shows a patch target without saying which module to name. Patching the defining module leaves the imported reference untouched, so the real call still runs.

**Trigger case:** none yet.

**Evidence:** none yet.

## Fail for the intended reason

**Type:** rule

**Rule:** Run the single test by node ID first. For a regression, confirm it fails on the intended assertion before changing the code, and avoid broad assertions that also pass on a setup error. Report the runner, failed and skipped tests, and checks blocked by missing dependencies.

**Reason:** SKILL.md > Test-Driven Development (TDD) asks for a failing test but not for the right failure. An import error also turns a test red.

**Trigger case:** none yet.

**Evidence:** none yet.

## Follow the project's coverage policy

**Type:** CORRECTION
**Replaces:** SKILL.md > Coverage Requirements

**Rule:** Use the coverage policy the project defines instead of the fixed 80% overall and 100% on critical paths.

**Reason:** The upstream section fixes numbers that may not match the project's own policy.

**Trigger case:** none yet.

**Evidence:** none yet.
