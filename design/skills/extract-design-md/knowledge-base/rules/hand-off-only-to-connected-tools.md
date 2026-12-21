---
overrides: "1. Hand off to the `manage-design-system` skill for the MCP create/update calls"
source: case
---
## Hand off only to connected tools

**Replaces:** SKILL.md > Phase 4: Integration (Optional)

**Rule:** Do not assume Stitch, its MCP tools or the `design-md`, `extract-static-html` and `manage-design-system` skills are installed. To load the design system into a design tool, hand `DESIGN.md` to that tool's own import skill or connector, and call no tool the user has not connected.

**Reason:** Phase 4 hands off to `manage-design-system` for Stitch MCP calls, which most users do not have.

**Evidence:** none yet (carried over from the fork; Needs a case).
