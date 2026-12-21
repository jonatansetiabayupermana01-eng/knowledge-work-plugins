# Working without Stitch

Carried over from the fork's own changes to this skill (used until 2026-12-20), kept here when SKILL.md went back to the Stitch text. No failure has been recorded yet, so each entry is ranked Needs a case.

## Generation notes for any tool

**Type:** CORRECTION
**Replaces:** SKILL.md > 6. Stitch Generation Notes

**Rule:** Read "Stitch" in the generation notes as any UI generation tool. Title section 6 of the output "Design System Notes for Generation" and write its prompts for the tool the user names, or for no particular tool.

**Reason:** The upstream text assumes the reader generates screens in Stitch.

**Trigger case:** none yet.

**Evidence:** none yet.

## Hand off only to connected tools

**Type:** CORRECTION
**Replaces:** SKILL.md > Phase 4: Integration (Optional)

**Rule:** Do not assume Stitch, its MCP tools or the `design-md`, `extract-static-html` and `manage-design-system` skills are installed. To load the design system into a design tool, hand `DESIGN.md` to that tool's own import skill or connector, and call no tool the user has not connected.

**Reason:** Phase 4 hands off to `manage-design-system` for Stitch MCP calls, which most users do not have.

**Trigger case:** none yet.

**Evidence:** none yet.
