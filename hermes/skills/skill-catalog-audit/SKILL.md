---
name: skill-catalog-audit
description: Use when vetting agent skills. Read-only catalog audit.
---

# Skill catalog audit

Read-only. Never install, run third-party code, edit profiles, or send private data.

## Order
1. `skills_list` (own profile) = what is active. Fact.
2. Local bundled catalog: `find ~/.hermes/hermes-agent/skills ~/.hermes/hermes-agent/optional-skills -name SKILL.md`; read frontmatter `description:` only (cheap). Bundled skills exist beyond the profile's active list; activation is a profile config step, so label them "bundled, not active".
3. Official vendors in priority order: Anthropic, Hermes docs, Google (`github.com/google/skills`), Microsoft (`github.com/microsoft/skills`), OpenAI (`github.com/openai/skills`). Community only if asked.
4. Read the candidate's SKILL.md (raw.githubusercontent.com or blob URL). README titles alone are not an audit.

## Pitfalls
- Prove "official" by org + README wording. A repo that self-labels "Community" (e.g. googleworkspace/cli) is not official Google.
- `web_extract` blocks GitHub `tree/` directory pages; api.github.com via terminal may fail. Blob/README/raw URLs work. If a directory listing is needed, use a labelled third-party mirror (e.g. treq.dev/skills/<vendor>/), mark its claims "mirror, unverified", and still read the official SKILL.md before recommending.
- Check repo status in README before recommending: openai/skills is marked deprecated (points to openai/plugins); microsoft/skills is "work in progress". Report it.
- Extractor truncates long READMEs; full text is saved to `cache/web/*.md` - grep it instead of claiming "none found".
- Never say "not found" without stating scope actually searched; say "not checked" for unread catalogs.
- Separate skill vs plugin/MCP/CLI, bundled vs external, fact vs guess; flag install deps (npx, pip, Poppler), OAuth, and mutating features (auto-fix, send).
- Skip duplicates of active skills (e.g. OpenAI `pdf` vs `ocr-and-documents` / Hermes `pdf`) -> HOLD.

## Output
Table per bot: skill name, exact URL/path, function, access/deps/risk, status (active / bundled / unknown), verdict (candidate/HOLD). Respect max-candidates and word limits. Close with gaps.
