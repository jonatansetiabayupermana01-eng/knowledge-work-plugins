---
overrides: "1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it."
source: user
---
## Search with the built-in web tools; no MCP needed

**Replaces:** SKILL.md > step 1 of the background agent's job, which names no tools.

**Rule:** For web sources, search with Claude Code's built-in WebSearch tool and read pages with WebFetch. No MCP server such as exa or firecrawl is needed. Never stop or ask because one is missing. Primary sources still come first.

**Reason:** The agent may otherwise wait for, or ask about, search tools that this setup does not have.

**Stated by:** the user, 2026-12-22.
