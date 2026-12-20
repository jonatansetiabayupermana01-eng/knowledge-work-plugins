# Local rules: extract-design-md

This file keeps the fork's own changes to this skill, used until 2026-12-20. SKILL.md now carries the upstream text from Google Stitch (Apache-2.0). These rules add to that text. Where the two differ, follow these rules.

## Stay tool-neutral

The upstream text is written for Google Stitch. Do not assume Stitch, its MCP tools or the `design-md`, `extract-static-html` and `manage-design-system` skills are installed. Use them only when the user has them.

- Write the finished DESIGN.md to `DESIGN.md` in the project root, where other tools look for it, not to `.stitch/DESIGN.md`.
- Keep working files in `.design/`. In live-URL mode, pass `--screenshot '.design/live-url-screenshot.png'` explicitly, because the script's default is `.stitch/live-url-screenshot.png`.
- Read "Stitch" in the generation notes as any UI generation tool. Title section 6 "Design System Notes for Generation" and write its prompts for the tool the user names, or for no particular tool.
- Phase 4: when the user wants to load the design system into a design tool (Stitch, Figma, a component library), hand the DESIGN.md to that tool's own import skill or connector. Do not call a tool the user has not connected.
