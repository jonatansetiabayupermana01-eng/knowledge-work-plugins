# Maintaining knowledge-work-plugins

## What is installed

Commit the built SKILL.md and its references, knowledge-base files and scripts. Installation reads the plugin directories directly. The source cache stays outside Git. Changes to managed guides must include their regenerated patches. Never install a folder from the cache.

The inventory covers the 12 plugins in [the registry](metadata/skill-registry.json). Other marketplace entries and the orchestrator stay outside this process. The [audit](metadata/skill-audit.json) compares every registered guide and its files with the [locked sources](metadata/upstream-lock.json). The first source is the comparison baseline. Additional sources record contributions, including guidance used indirectly. The historical registry status describes the fork release, while the audit measures the actual differences. A change in a script counts even if the guide is identical.

## Local knowledge

Local knowledge added on top of an upstream skill lives in `knowledge-base/` inside that skill (until 2026-12-20 the folder was `extensions/`). The Docker compose checks moved there from `references/` on 2026-12-20. Upstream syncs never touch it. Since 2026-12-21 it follows the two-folder layout of the [skill-knowledge-base guide](https://github.com/suroto-kuncoro/skill-knowledge-base) (main 9396223): `knowledge-base/rules/` for entries that contradict an upstream line, applied every time the skill runs, each naming that exact line in `overrides:`; and `knowledge-base/my-reference/` for everything else, each file opening with a "Read when" line. The hook in each plugin's `hooks/` (a copy of `scripts/kb/inject_rules.py`, with `scripts/kb/kb_trust.py` next to it for the optional trust check, which is off until a trust file exists; see skill-knowledge-base `docs/security.md`) adds the rules and the list of "Read when" lines when the skill runs, so SKILL.md carries no pointer lines. `evaluations/e2e/run_hooks_e2e.sh` runs the hooks of the data, multimedia and design plugins in real Claude Code (seven short sessions, needs a signed-in `claude`); run it after changing the hook. It loads each plugin with `--plugin-dir` plus the dependencies its `plugin.json` declares (`plugin_dirs.py` fetches Impeccable and Taste Skill at their pinned commits, because `--plugin-dir` alone does not install them and design 1.4.0 then does not load). It reports a skill the model never called as NOT-INVOKED, apart from a hook that did not run or added nothing, and marks a baseline that already follows the rule. The pytorch pair runs on a temporary copy of `data/` with the test-only rule `evaluations/e2e/fixtures/pytorch-return-dict.md`, because upstream `pytorch-patterns` already states the real rule. `scripts/kb/` holds the guide's scripts: `check_kb.py`, which `evaluations/test_kb_hook.py` runs on every knowledge base, and `kb_export.py` for bots without hooks. A rule whose upstream line disappears fails that test as stale, so a monthly sync that drops the line keeps the skill on its pinned revision until the rule is updated or removed. The Data pilot skills `analyze`, `create-viz`, `data-visualization`, `machine-learning` and `validate-model` still link their entries inside their procedure text, now under `my-reference/`. A few one-sentence corrections from before 2026-12-21 stay in the SKILL.md patch on their own line. Entries carried over from the fork's own guides have no recorded failure yet and say so (Needs a case). Of the unapplied maintenance patches, only 17 still names the folder: `scripts/record.py` accepts new files only under `extensions/`. Change that check to `knowledge-base/` when applying patch 17.

## Upstream skills with local rules

35 of the 36 single-source ECC and Matt guides use pinned upstream text with the local header and `knowledge-base/` entries that the plugin hook delivers (`contract-first` and `frontend-design-direction` have none). Until 2026-12-21 they pointed to one `knowledge-base/local-rules.md` with a priority instruction. `design/extract-design-md` follows the same pattern with the Stitch text since 2026-12-20; its script and tests are unmodified Stitch files. They are marked extended in the registry. The [lock](metadata/upstream-lock.json) records exact revisions and companion file hashes. The [source map](SKILL-SOURCES.md) lists every guide. The local body and its examples remain inside each skill. Relative links are rebased where needed. Keep the built files and unified diffs in Git. Never replace an entire plugin or copy upstream files into knowledge-base. Check the merged result with the audit, verifier and behavioral tests after a revision change.

remotion-video-creation switched to the ECC text on 2026-12-21 with one knowledge-base entry, `frame-checks.md`. The upstream version lost to the fork on 2026-12-20, and in a first retest on 2026-12-21 the fork won two of three new questions because the upstream answers left out the frame checks (frames 19 and 20, the last frame, an empty slide list). The entry holds only that missing step. On the same three questions, upstream with the entry won one and tied two against the fork answers from the first retest. frontend-design-direction switched to the ECC text on 2026-12-21: it lost twice on 2026-12-20 (one critical failure), but tied on all three new questions in the retest, with both versions passing every criterion. The fork's brief-only guidance has no entry because the upstream version handled the brief-only questions; add one only when a failure is recorded. The retest record is kept outside the repository.

The shared MCP routing guide lives at `engineering/docs/capability-surface-selection.md`. The build checks its locked digest and can restore it. Both local Data references remain pinned copies of the full upstream documents so existing links keep working.

Review each pinned example exception in `metadata/example-exceptions.json`. An entry must match a managed source file, language, location and exact block digest. Recheck the reason when any block changes. Local examples are always checked.

## Auto-sync

[upstream-sync](.github/workflows/upstream-sync.yml) runs on the 1st of each month and on demand (Actions, Monthly upstream sync, Run workflow). [scripts/sync.py](scripts/sync.py) fetches the newest commit of each upstream, replaces every managed file of the skills whose rule in `metadata/integrations/` has mode `copy` or `patch`, re-applies the stored patch with a three-way merge, regenerates the patch, and moves the pins in the lock, registry and source links. [scripts/check.sh](scripts/check.sh) then runs every check below. A skill is kept only if its patch applies and the checks pass; the others stay on their pinned revision and are listed in the pull request. The workflow opens a draft pull request only when at least one skill changed. It never pushes to main and never merges. Review the pull request, then mark it ready and merge. For a Data pilot skill, run the release gate first. Upstream files added beside a skill are listed in the pull request but not copied.

The workflow needs "Allow GitHub Actions to create and approve pull requests" under Settings, Actions, General. Without it the sync still runs and pushes its branch, but opening the pull request fails.

Copied as is (40): 13 ECC and Matt Pocock skills that replaced the seven combined skills on 2026-12-22 (`academic-research/deep-research`, `academic-research/scientific-thinking-literature-review`, `design/motion-advanced`, `design/motion-foundations`, `design/motion-patterns`, `engineering/conventional-commit-review`, `engineering/implement`, `engineering/pr`, `infrastructure/homelab-network-setup`, `infrastructure/homelab-pihole-dns`, `infrastructure/homelab-vlan-segmentation`, `infrastructure/homelab-wireguard-vpn`, `security/security-review`), and 27 Anthropic skills: `cowork-plugin-management/cowork-plugin-customizer`, `data/build-dashboard`, `data/explore-data`, `data/sql-queries`, `data/write-query`, `design/design-critique`, `design/design-handoff`, `design/design-system`, `design/research-synthesis`, `design/user-research`, `design/ux-copy`, `engineering/incident-response`, `engineering/standup`, `engineering/tech-debt`, `enterprise-search/digest`, `enterprise-search/knowledge-synthesis`, `enterprise-search/source-management`, `product-management/competitive-brief`, `product-management/metrics-review`, `product-management/product-brainstorming`, `product-management/roadmap-update`, `product-management/stakeholder-update`, `product-management/synthesize-research`, `productivity/memory-management`, `productivity/start`, `productivity/task-management`, `productivity/update`.

Local patch re-applied (55):

- Anthropic (19): `cowork-plugin-management/create-cowork-plugin`, `data/analyze`, `data/create-viz`, `data/data-context-extractor`, `data/data-visualization`, `data/statistical-analysis`, `data/validate-data`, `design/accessibility-review`, `engineering/architecture`, `engineering/code-review`, `engineering/debug`, `engineering/deploy-checklist`, `engineering/documentation`, `engineering/system-design`, `engineering/testing-strategy`, `enterprise-search/search`, `enterprise-search/search-strategy`, `product-management/sprint-planning`, `product-management/write-spec`.
- ECC (27): `academic-research/scholar-evaluation`, `ai-engineering/agent-architecture-audit`, `ai-engineering/agent-eval`, `ai-engineering/eval-harness`, `cowork-plugin-management/skill-stocktake`, `data/pytorch-patterns`, `data/recsys-pipeline-architect`, `data/structured-text-extraction`, `design/frontend-design-direction`, `engineering/api-design`, `engineering/benchmark`, `engineering/contract-first`, `engineering/database-migrations`, `engineering/mcp-server-patterns`, `engineering/python-testing`, `infrastructure/deployment-patterns`, `infrastructure/docker-patterns`, `infrastructure/kubernetes-patterns`, `infrastructure/network-config-validation`, `infrastructure/network-interface-health`, `infrastructure/terraform-patterns`, `multimedia/blender-motion-state-inspection`, `multimedia/manim-video`, `multimedia/remotion-video-creation`, `multimedia/video-editing`, `security/agent-security-hardening`, `security/mcp-dependency-review`.
- Matt Pocock (8): `cowork-plugin-management/retro`, `cowork-plugin-management/writing-for-agents`, `engineering/prototype`, `product-management/wayfinder`, `productivity/decision-interview`, `productivity/handoff`, `productivity/teach`, `productivity/to-questionnaire`.
- Google Stitch (1): `design/extract-design-md`.

Not auto-synced (4): `data/machine-learning`, `data/validate-model`, `productivity/planning`, `productivity/prompt-enhancer`. These are written here. `productivity/planning` keeps the fork text: its ECC source, agentic-engineering, is a different skill (0% shared lines), so the 2026-12-20 switch to that body was reverted on 2026-12-21. Update them by hand.

To make a skill auto-sync, add a `copy` or `patch` rule for it and store its local changes as patches under `patches/`. The 13 Anthropic skills edited in place and `extract-design-md` were converted this way on 2026-12-20.

## Data pilot

| Guide | Update from | Keep here |
|---|---|---|
| analyze | Anthropic | Metric definitions, uncertainty, requested format and writing examples |
| create-viz | Anthropic | User currency, chart routing, delivery and export checks |
| data-visualization | Anthropic | Chart exceptions, accessible labels, storytelling, plotting recipes and PDF verification |
| machine-learning | ECC mle-workflow as the complete engineering reference | Local entry point based on the fork, training boundaries, model choices, splits and comparison script |
| validate-model | Fork guide plus selected ECC audit concepts | Independent evidence review, test reuse, serving parity and replay |
| pytorch-patterns | ECC body and reference | Local tensor and loss contracts, CPU check and routing |
| structured-text-extraction | ECC body and reference | Local privacy, schema checks and order parser |

Machine-learning keeps its local entry point and loads the engineering reference on demand. The other two ECC Data guides incorporate the pinned body directly. Use the local rules first. Its required constraints apply even if no knowledge-base file is loaded. In particular, keep final test data out of tuning. The comparison base for machine-learning is the original fork entry point. The source of the engineering workflow is ECC. This distinction keeps ECC changes out of the local routing patch. The three reference copies retain ECC's original text. Treat their example commands as illustrative.

## Reproduce

Use Python 3.11+, Git 2.39+, Node 20+ and the dependencies in [evaluations](evaluations/README.md). Run from the root.

```sh
python3 -I -B scripts/build.py --fetch
python3 -I -B scripts/audit.py
python3 -I -B evaluations/verify_knowledge.py
python3 -I -B evaluations/verify_data_source.py
python3 -I -B evaluations/check_data.py
python3 -I -B -m unittest discover -s evaluations
```

[checks](.github/workflows/checks.yml) runs `scripts/check.sh` with these dependencies on every pull request and push to main, and fails when `metadata/skill-audit.json` is stale.

Set SKILL_CACHE to reuse a verified directory offline. Fetch checks each SHA-256, including the legacy Anthropic tokenizer. The cache defaults to ~/.cache/knowledge-work-plugins. A corrupt file fails verification. Remove only that cache entry before fetching again. To reconstruct managed outputs in a disposable checkout use build.py --restore. This overwrites managed outputs. The default is read-only.

The frozen baseline uses NFKC and the pinned legacy tokenizer on each description separately. Compare all descriptions and the subset allowing model invocation. Neither sum may grow. This is a consistent proxy for comparisons, not a billable Claude count. The guide total includes frontmatter and excludes optional files. Review descriptions above 100 tokens and lexical pairs at Jaccard 0.25 or higher. Vocabulary overlap alone cannot establish a routing error.

## Release gate

Run [paired prompt checks](evaluations/pilot/README.md) manually for changed skills, recording evidence before promotion. The seven pilot skills have three scenarios each. Use the previous release and the candidate, optionally an equivalent upstream version. Do not promote when evidence is missing or any required check regresses. No model is called from CI. Compare exact Git artifacts and keep usage records private.

## Marketplace name

The marketplace is named `work-plugins`. Claude Code 2.1.353 refuses to add a marketplace called `knowledge-work-plugins` unless it comes from github.com/anthropics, and it rejects third-party plugin names that start with `claude-`, `anthropic-`, `anthropics-` or `cc-plugin-`. Anthropic's `claude-for-financial-advisors` is therefore listed as `financial-advisors`, with the same source and pin. Plugin and skill names are unchanged.

To move an existing install to the new name:

```sh
claude plugin marketplace remove knowledge-work-plugins
claude plugin marketplace add suroto-kuncoro/work-plugins
claude plugin install data@work-plugins
```

Reinstall each plugin you use under `@work-plugins`. Plugin READMEs copied unchanged from upstream still show `@knowledge-work-plugins`; they stay identical to upstream so syncs don't conflict.

## Scope and budget

The registry, lock and audit cover 99 skills in 12 plugins. `design/extract-design-md` is modified from Google Stitch (Apache-2.0, comparison base in the lock). `productivity/prompt-enhancer` is the owner's own text, compared against its first merged version. The description budget was raised once, from 4,384 to 4,495 tokens, to admit those two skills after their descriptions were shortened. Any further skill needs the same decision: raise the budget with a written reason, or trim existing descriptions. On 2026-12-22 it was raised from 4,495 to 5,423 tokens (automatic invocation 4,419 to 5,340) to split the seven combined skills into 23 verbatim upstream skills. The owner chose easier upkeep over a smaller description load; the upstream descriptions are used unchanged so the monthly sync needs no patch for them. The same day ten of the 23 overlapped with another one and were folded into it as `knowledge-base/my-reference/` summaries, which brought the budget down to 4,923 tokens (automatic 4,856). Those summaries are local text: the monthly sync does not update them, so recheck them against the absorbed skill's upstream source, which the lock still lists as an extra origin of the parent skill. `data/statistical-analysis` carries four such summaries from K-Dense-AI/scientific-agent-skills (MIT, e4e38c1): `power-and-sample-size` (from `statistical-power`), `assumptions-and-test-choice` and `effect-sizes-and-reporting` (from `statistical-analysis`) and `experimental-design`. K-Dense is not in the lock, so recheck them by hand against those upstream skills.

## External marketplace entries

`impeccable` (pbakaus/impeccable, Apache-2.0), `taste-skill` (Leonxlnx/taste-skill, MIT), `financial-advisors` (anthropics/claude-for-financial-advisors, Apache-2.0), `cli-anything` (HKUDS/CLI-Anything, Apache-2.0), `pyramid-principle` (tyroneross/pyramid-principle, Apache-2.0) and `logo-design` (kaankiziltug/logo-design-skill, MIT) install from their own repositories at a pinned commit. Nothing is copied, so they stay outside the registry, the audit and the token budget. `bump-plugin-shas.yml` moves their pins like the other external entries. See [the source map](SKILL-SOURCES.md) and [notices](THIRD-PARTY-NOTICES.md).

## Upstream status (2026-12-20)

- **Anthropic:** merged up to cda82fc by a normal Git merge, not the Sync fork button. The only conflict was the Data plugin version, kept at the fork's 1.3.0 because the 1.1.1 Definite fix was already here.
- **ECC:** This local experiment pins verification-loop separately at 794513a for testing-strategy. Other ECC files retain their previous pins. This is independent of the staged patches.
- **Matt Pocock:** no file this fork uses changed after the pin.

Maintenance patches 03-17 are not applied. Patch 18 is dropped: the verification-loop update it carried is applied by the separate pin above. The monthly sync in patches 16-17 depends on the per-plugin rollout in 03-15 and on the Data pilot, so [Auto-sync](#auto-sync) uses a smaller workflow of its own instead. The rest of the Anthropic repository is still merged by hand as above.

## Known red check

The `scan` check is not required. It fails on entries the policy scanner cannot assess: `mintlify`, `financial-advisors`, `cli-anything`, `pyramid-principle` and `logo-design` (the scanner's token request returns HTTP 401), `security-guidance` (too large), `impeccable` (one oversized JSON file) and `taste-skill` (an mp4 file). These failures come from the scanner or the upstream plugins, not from files in this repository.
