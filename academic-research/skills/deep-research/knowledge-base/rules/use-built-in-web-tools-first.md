---
overrides: "At least one of:"
overrides: "For EACH sub-question, search using available MCP tools:"
source: user
---
## Search with the built-in web tools; no MCP needed

**Replaces:** SKILL.md > MCP Requirements and Step 2, which require firecrawl or exa MCP tools.

**Rule:** Search with Claude Code's built-in WebSearch tool and read pages with WebFetch. No MCP server such as exa or firecrawl is needed. Never stop or ask because one is missing.

**Reason:** The built-in tools are enough for this setup. The upstream text makes firecrawl or exa a requirement, so the skill can stop before searching at all.

**Stated by:** the user, 2026-12-22.
