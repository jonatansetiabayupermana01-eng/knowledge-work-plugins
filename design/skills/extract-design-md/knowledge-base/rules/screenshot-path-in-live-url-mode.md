---
overrides: "--screenshot '.stitch/live-url-screenshot.png'"
source: case
---
## Screenshot path in live-URL mode

**Replaces:** SKILL.md > 4. Alternative Input: From a Live URL

**Rule:** Pass `--screenshot '.design/live-url-screenshot.png'` explicitly, and read that path wherever the upstream text names `.stitch/live-url-screenshot.png`.

**Reason:** The script's default writes into `.stitch/`, which the entry above no longer uses.

**Evidence:** none yet (carried over from the fork; Needs a case).
