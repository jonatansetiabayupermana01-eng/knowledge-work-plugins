# What Compose actually built

Read when the running setup differs from the files, or when reviewing build inputs.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Check the merged configuration

**Type:** rule

**Rule:** Identify the project name, the Compose files in merge order, active profiles and the build target, and compare the resulting ports, mounts and command with the intended environment; on a trusted project, `docker compose config --quiet` validates the model. Read only redacted values. Propose a diff or diagnosis without starting services or removing volumes.

**Reason:** SKILL.md > Override Files shows that overrides load automatically but not how to see their combined effect; a development override can publish a debugger or hide files copied into the image.

**Trigger case:** none yet.

**Evidence:** none yet.

## Build inputs and risky settings

**Type:** rule

**Rule:** Check the dependency lock, platform and build context, pass private build inputs through secret mounts, and confirm the final stage holds only runtime files and its user can write only where intended. Flag privileged mode or a mounted engine socket for explicit justification.

**Reason:** SKILL.md > Dockerfile Hardening covers tags, users and secrets in layers, but not build-time secrets or the engine socket.

**Trigger case:** none yet.

**Evidence:** none yet.
