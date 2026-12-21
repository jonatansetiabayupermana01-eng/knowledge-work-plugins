# Opening a file for inspection

Read when opening a .blend file, or when only images are available.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Work on a copy with scripts off

**Type:** rule

**Rule:** Inspect a copy of the file, keep automatic execution of embedded scripts disabled for unfamiliar files, and record any drivers that stay disabled as a result, since they can change the motion. If only images are available, name the visible symptoms and say which measurements cannot be made.

**Reason:** SKILL.md > Inspection Workflow runs Blender Python on the scene but does not say that a .blend file can carry scripts that run on open.

**Trigger case:** none yet.

**Evidence:** none yet.
