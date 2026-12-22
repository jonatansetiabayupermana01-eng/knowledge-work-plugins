# Knowledge Work Plugins · 2026-12-19

Existing plugin directories and skill IDs remain intact. The marketplace ID is `work-plugins` (renamed 2026-12-20: Claude Code reserves `knowledge-work-plugins` for Anthropic). Five local plugins were added. No external marketplace entries were imported from Matt or ECC. The Data plugin restores the owner’s v4.4.1 text routing and visualization fixes, including PDF placeholder handling. See [the source map](SKILL-SOURCES.md).

| Plugin | Skills | New | Updated |
|---|---:|---:|---:|
| [cowork-plugin-management](cowork-plugin-management/README.md) | 3 | 1 | 1 |
| [data](data/README.md) | 14 | 2 | 4 |
| [design](design/README.md) | 9 | 2 | 1 |
| [engineering](engineering/README.md) | 17 | 7 | 6 |
| [enterprise-search](enterprise-search/README.md) | 5 | 0 | 2 |
| [product-management](product-management/README.md) | 9 | 1 | 2 |
| [productivity](productivity/README.md) | 9 | 5 | 0 |
| [academic-research](academic-research/README.md) | 3 | 3 | 0 |
| [ai-engineering](ai-engineering/README.md) | 3 | 3 | 0 |
| [infrastructure](infrastructure/README.md) | 7 | 7 | 0 |
| [multimedia](multimedia/README.md) | 4 | 4 | 0 |
| [security](security/README.md) | 3 | 3 | 0 |


## Unreleased · 2026-12-22

- The seven skills that combined several sources are split back into the 23 upstream skills they drew on, copied verbatim at the pinned revision and added to auto-sync (50 copied, 55 patched, 4 manual; 109 skills). `motion-design` becomes ECC `motion-foundations`, `motion-patterns` and `motion-advanced`; `commit-and-pr` becomes Matt `pr` and ECC `conventional-commit-review`; `implement` becomes Matt `implement` and `implement-spec`; `literature-review` becomes ECC `scientific-thinking-literature-review` and the OpenAlex, PubMed and USPTO database skills; `research` becomes Matt `research` with ECC `deep-research` and `research-ops`; `homelab-network-setup` becomes the five ECC homelab skills; `security-review` becomes ECC `security-review` (with `cloud-infrastructure-security.md`), `django-security`, `laravel-security` and `springboot-security`. The fork's rewritten text is dropped; `implement` keeps one rule (leave commits to the user) and one reference entry (use testing-strategy when no tdd skill is installed). A new rule stated by the owner: `research` and `deep-research` search with Claude Code's built-in WebSearch and WebFetch, need no MCP server, and never stop because one is missing. Descriptions rise from 4,495 to 5,423 tokens and the budget is raised to match; guide total 175,991 to 227,329. The example verifier gains a `locked-fragment` exception for 11 upstream blocks that mix languages, and accepts the placeholder links in `deep-research`'s report template.

- Ten of the 23 split skills overlapped with another and are folded into it as `knowledge-base/my-reference/` summaries of at most 300 words, marked Needs a case: `django-security`, `laravel-security` and `springboot-security` into `security-review`; the OpenAlex, PubMed and USPTO database skills into `scientific-thinking-literature-review`; `homelab-network-readiness` into `homelab-network-setup`; `implement-spec` into `implement`; Matt's `research` and ECC `research-ops` into `deep-research`, which keeps the built-in-search rule. 99 skills (40 copied, 55 patched, 4 manual). Descriptions 5,423 to 4,923 tokens, automatic 5,340 to 4,856; budget lowered to match. The absorbed sources stay in the lock as extra origins of the parent skill.

- The knowledge-base hook follows skill-knowledge-base PR #18: each plugin's `hooks/` now also holds `kb_trust.py`, and the hook runs the trust check before it adds anything. With no trust file (`KB_TRUST_FILE`, else `~/.config/skill-knowledge-base/trust.json`) the check is off and the hook works as before; the text it adds is byte-identical for all 44 knowledge bases. With a trust file, a failed check adds only a notice and none of the rules. No plugin ships a `kb-manifest.json` yet, so turning the check on withholds the rules until manifests are written. `evaluations/test_kb_hook.py` checks both copies and the fail-closed case, and runs the hook with an empty HOME.

## 2026-12-21

- Knowledge bases move to the two-folder layout of skill-knowledge-base (main 9396223). The 12 `CORRECTION` entries become 12 files in `knowledge-base/rules/`, each naming the exact upstream line it overrides; the other entries move to `knowledge-base/my-reference/` with a "Read when" line. Every plugin with a knowledge base ships `hooks/hooks.json` and `hooks/inject_rules.py`, which add the rules and the "Read when" list when the skill runs. The pointer lines leave SKILL.md and 39 stored patches. `evaluations/test_kb_hook.py` checks the layout, stale overrides and the hooks. `number-format.md` and `time-series.md` lose one sentence each to stay within 300 words with their "Read when" line.
- The 35 `knowledge-base/local-rules.md` copies of the fork's old guides are replaced by entries in the skill-knowledge-base template. Content the upstream skill already covers, and preferences with no failure behind them, are dropped; `contract-first` keeps no entry. Pointer lines now say when to read each file, without "before answering" or local priority. Conflicts with the upstream text are labelled `CORRECTION`. Carried-over entries are marked Needs a case.
- `kubernetes-patterns` drops `references/object-checks.md`, a fork-local file reached only through its local rules; the uncovered parts are knowledge-base entries now. `cpu-step.md` and `order-parser.md` get their own pointer lines.
- `frontend-design-direction` switches to the ECC SKILL.md text with the fork's name and description, plus ECC's `scripts/check-evidence.js`, and joins auto-sync (54 patched, 12 manual). In a retest with three new questions it tied the fork on all three. `remotion-video-creation` follows with one knowledge-base entry, `frame-checks.md`, holding the frame checks the upstream text lacks: without it the fork won two of three questions, with it upstream won one and tied two. Counts are now 27 copied, 55 patched and 11 manual.
- Data `data-visualization`: `period_grid` no longer crashes with a pandas error when one series has several rows in a period. It raises a clear error, or sums them when `additive=True` marks counts or amounts (rates are never summed); a unit test covers both. The knowledge base adds a rule to use only columns that exist. `setup.md` and `time-series.md` are split into `setup.md`, `number-format.md`, `time-series.md` and `line-charts.md`, each within 300 words. Release gate A/C (one repeat, three cases): no critical failure or quality loss.
- A `checks` workflow runs `scripts/check.sh` on every pull request.
- `planning` returns to the fork's own text and leaves auto-sync. Its ECC source, agentic-engineering, covers agent engineering work, not personal assignments, and shares no lines with the fork version.

## 1.3 · 2026-12-20

- The marketplace is renamed `work-plugins`, because Claude Code reserves `knowledge-work-plugins` for Anthropic. Anthropic's financial advisors plugin is listed as `financial-advisors`. See [maintenance](MAINTENANCE.md) for moving an existing install.
- Design adds `extract-design-md` (from Google Stitch, Apache-2.0) and Productivity adds `prompt-enhancer`. The registry now holds 93 skills.
- Impeccable and Taste Skill are listed as external entries pinned to a commit.
- Move 7 more guides to their locked upstream bodies with local activation and priority rules. This group includes scholar-evaluation, skill-stocktake, planning, decision-interview, handoff, teach, to-questionnaire.
- Move 4 more guides to their locked upstream bodies with local activation and priority rules. This group includes pytorch-patterns, contract-first, mcp-server-patterns, structured-text-extraction.
- Move 8 more guides to their locked upstream bodies with local activation and priority rules. This group includes api-design, database-migrations, deployment-patterns, kubernetes-patterns, terraform-patterns, video-editing, prototype, wayfinder. frontend-design-direction and remotion-video-creation stay as fork rewrites until they match the fork in a new test.
- Fifteen ECC and Matt skills switch to the upstream SKILL.md text, keeping the fork's name and description. The fork's earlier guide for each is kept in `knowledge-base/local-rules.md` and takes precedence where the two differ. Descriptions stay at 4,495 tokens; the SKILL.md total rises from 112,763 to 139,129. See [maintenance](MAINTENANCE.md).
- Engineering `testing-strategy` pins ECC `verification-loop` at 794513a and separates cached test results from fresh runs. Staged maintenance patch 18, which carried the same update, is dropped.
- Monthly auto-sync: [upstream-sync](.github/workflows/upstream-sync.yml) updates 81 of 93 skills from their sources, re-applies local patches and opens a draft pull request with the skills that conflicted or failed checks. 12 skills stay manual. The 13 Anthropic skills edited in place now keep their changes as patches, and the 23 unchanged Anthropic skills gained copy rules.
- `extract-design-md` returns to the Stitch text, script and tests. The short description and the tool-neutral output paths and hand-off steps move to its header and `knowledge-base/local-rules.md`. Descriptions stay at 4,495 tokens.
- Synced with Anthropic up to cda82fc. Seven Data guides now keep optional detail in `knowledge-base/` (maintenance pilot; the folder was first named `extensions/`).

## 1.2 · Skills update against cec41a2

- Data adds structured text extraction, including a local orders example. Validation can reconcile two reports and check the residual with decimal arithmetic.
- Engineering adds commit and PR drafting, plus explicit implementation from tickets. The existing guides add domain vocabulary, codebase onboarding and pre-PR verification.
- Cowork Plugin Management adds session retrospectives and a read-only scan of explicitly changed skills.
- The 12-plugin registry now contains 91 skills. The table above records the previous release. Three of the five additions require explicit invocation. The marketplace ID stays unchanged. No hooks, scheduler or orchestration runtime are installed.

## 1.1 · Audit fixes

- Restore all six connector manifests in the ZIP and leave Definite unconfigured until a real endpoint is supplied.
- Align rupiah and signed currency labels across charts, handle SVG/JPEG placeholders and tighten PDF checks.
- Reject malformed CSV rows, numeric copies of the target and inconsistent replay metadata. Keep valid quoted multiline fields.
- Keep generated skills under hidden parent directories in the ZIP. Validate YAML and exclude symlinks, caches and the output itself.
- Verify skill resources, connectors and more examples with optimization-safe checks. Add [reproducible Data history](provenance/README.md).
- Clarify installation, search scope, CSV headers, defensive application review and container deployment decisions.

The table counts SKILL.md entries. Script-only fixes, including the data context packager, do not change those counts.
