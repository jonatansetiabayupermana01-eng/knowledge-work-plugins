# Where the output goes

Carried over from the fork's own changes to this skill (used until 2026-12-20), kept here when SKILL.md went back to the Stitch text. No failure has been recorded yet, so each entry is ranked Needs a case.

## DESIGN.md in the project root

**Type:** CORRECTION
**Replaces:** SKILL.md > Phase 3: Write the DESIGN.md

**Rule:** Write the finished file to `DESIGN.md` in the project root, not `.stitch/DESIGN.md`, and keep working files in `.design/`.

**Reason:** Other tools look for `DESIGN.md` at the root; the `.stitch/` folder only suits Stitch users.

**Trigger case:** none yet.

**Evidence:** none yet.

## Screenshot path in live-URL mode

**Type:** CORRECTION
**Replaces:** SKILL.md > 4. Alternative Input: From a Live URL

**Rule:** Pass `--screenshot '.design/live-url-screenshot.png'` explicitly, and read that path wherever the upstream text names `.stitch/live-url-screenshot.png`.

**Reason:** The script's default writes into `.stitch/`, which the entry above no longer uses.

**Trigger case:** none yet.

**Evidence:** none yet.
