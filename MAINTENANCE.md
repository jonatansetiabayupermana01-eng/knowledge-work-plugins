# Maintaining knowledge-work-plugins

## What is installed

Commit the built SKILL.md and its references, knowledge-base files and scripts. Installation reads the plugin directories directly. The source cache stays outside Git. Changes to managed guides must include their regenerated patches. Never install a folder from the cache.

The inventory covers the 12 plugins in [the registry](metadata/skill-registry.json). Other marketplace entries and the orchestrator stay outside this process. The [audit](metadata/skill-audit.json) compares every registered guide and its files with the [locked sources](metadata/upstream-lock.json). The first source is the comparison baseline. Additional sources record contributions, including guidance used indirectly. The historical registry status describes the fork release, while the audit measures the actual differences. A change in a script counts even if the guide is identical.

## Local knowledge

Local knowledge added on top of an upstream skill lives in `knowledge-base/` inside that skill (until 2026-12-20 the folder was `extensions/`). The Docker compose checks moved there from `references/` on 2026-12-20. Upstream syncs never touch it. Every file there needs a pointer line in SKILL.md that says when to read it, kept as a patch, because Claude does not open a folder on its own. A knowledge-base file may add to the upstream guide but not contradict it; a correction goes in the patch to SKILL.md. Of the unapplied maintenance patches, only 17 still names the folder: `scripts/record.py` accepts new files only under `extensions/`. Change that check to `knowledge-base/` when applying patch 17.

## Upstream skills with local rules

Since 2026-12-20, 15 ECC and Matt skills use the upstream SKILL.md: agent-architecture-audit, agent-eval, eval-harness, retro, writing-for-agents, recsys-pipeline-architect, benchmark, python-testing, docker-patterns, network-config-validation, network-interface-health, blender-motion-state-inspection, manim-video, agent-security-hardening and mcp-dependency-review. Each SKILL.md is managed in `metadata/integrations/<plugin>.json`: the patch in `patches/` only swaps in the fork's name and description and adds one pointer line to `knowledge-base/local-rules.md`. That file keeps the fork's earlier guide and takes precedence where it differs from the upstream text, so the pointer line is the correction this section allows. Companion files linked by the upstream text (`writing-for-agents/SKILL-MECHANICS.md`, `manim-video/assets/network_graph_scene.py`) are managed copies. To update one of these skills, move the pin in the lock, run `build.py --fetch --restore` and check that the patch still applies.

The other 21 ECC and Matt skills with one source stay as fork rewrites until their tests and links are fixed: pytorch-patterns, contract-first and mcp-server-patterns fail unit tests with the upstream text; skill-stocktake, structured-text-extraction, frontend-design-direction, api-design, database-migrations, prototype, wayfinder, decision-interview, handoff, planning, teach, to-questionnaire, scholar-evaluation, deployment-patterns, kubernetes-patterns, terraform-patterns, remotion-video-creation and video-editing need linked files, verifier exceptions or local headers first.

## Data pilot

| Guide | Update from | Keep here |
|---|---|---|
| analyze | Anthropic | Metric definitions, uncertainty, requested format and writing examples |
| create-viz | Anthropic | User currency, chart routing, delivery and export checks |
| data-visualization | Anthropic | Chart exceptions, accessible labels, storytelling, plotting recipes and PDF verification |
| machine-learning | ECC mle-workflow as the complete engineering reference | Local entry point based on the fork, training boundaries, model choices, splits and comparison script |
| validate-model | Fork guide plus selected ECC audit concepts | Independent evidence review, test reuse, serving parity and replay |
| pytorch-patterns | ECC reference | Local tensor and loss contracts, CPU check and routing |
| structured-text-extraction | ECC reference | Local privacy, schema checks and order parser |

The full ECC documents are available on demand. Use the local entry point first. Its required constraints apply even if no knowledge-base file is loaded. In particular, keep final test data out of tuning. The comparison base for machine-learning is the original fork entry point. The source of the engineering workflow is ECC. This distinction keeps ECC changes out of the local routing patch. The three reference copies retain ECC's original text. Treat their example commands as illustrative.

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

Set SKILL_CACHE to reuse a verified directory offline. Fetch checks each SHA-256, including the legacy Anthropic tokenizer. The cache defaults to ~/.cache/knowledge-work-plugins. A corrupt file fails verification. Remove only that cache entry before fetching again. To reconstruct managed outputs in a disposable checkout use build.py --restore. This overwrites managed outputs. The default is read-only.

The frozen baseline uses NFKC and the pinned legacy tokenizer on each description separately. Compare all descriptions and the subset allowing model invocation. Neither sum may grow. This is a consistent proxy for comparisons, not a billable Claude count. The guide total includes frontmatter and excludes optional files. Review descriptions above 100 tokens and lexical pairs at Jaccard 0.25 or higher. Vocabulary overlap alone cannot establish a routing error.

## Release gate

Run [paired prompt checks](evaluations/pilot/README.md) manually for changed skills, recording evidence before promotion. The seven pilot skills have three scenarios each. Use the previous release and the candidate, optionally an equivalent upstream version. Do not promote when evidence is missing or any required check regresses. No model is called from CI. Compare exact Git artifacts and keep usage records private.

## Marketplace name

The marketplace is named `work-plugins`. Claude Code 2.1.353 refuses to add a marketplace called `knowledge-work-plugins` unless it comes from github.com/anthropics, and it rejects third-party plugin names that start with `claude-`, `anthropic-`, `anthropics-` or `cc-plugin-`. Anthropic's `claude-for-financial-advisors` is therefore listed as `financial-advisors`, with the same source and pin. Plugin and skill names are unchanged.

To move an existing install to the new name:

```sh
claude plugin marketplace remove knowledge-work-plugins
claude plugin marketplace add jonatansetiabayupermana01-eng/knowledge-work-plugins
claude plugin install data@work-plugins
```

Reinstall each plugin you use under `@work-plugins`. Plugin READMEs copied unchanged from upstream still show `@knowledge-work-plugins`; they stay identical to upstream so syncs don't conflict.

## Scope and budget

The registry, lock and audit cover 93 skills in 12 plugins. `design/extract-design-md` is modified from Google Stitch (Apache-2.0, comparison base in the lock). `productivity/prompt-enhancer` is the owner's own text, compared against its first merged version. The description budget was raised once, from 4,384 to 4,495 tokens, to admit those two skills after their descriptions were shortened. Any further skill needs the same decision: raise the budget with a written reason, or trim existing descriptions.

## External marketplace entries

`impeccable` (pbakaus/impeccable, Apache-2.0), `taste-skill` (Leonxlnx/taste-skill, MIT) and `financial-advisors` (anthropics/claude-for-financial-advisors, Apache-2.0) install from their own repositories at a pinned commit. Nothing is copied, so they stay outside the registry, the audit and the token budget. `bump-plugin-shas.yml` moves their pins like the other external entries. See [the source map](SKILL-SOURCES.md) and [notices](THIRD-PARTY-NOTICES.md).

## Upstream status (2026-12-20)

- **Anthropic:** merged up to cda82fc by a normal Git merge, not the Sync fork button. The only conflict was the Data plugin version, kept at the fork's 1.3.0 because the 1.1.1 Definite fix was already here.
- **ECC:** This local experiment pins verification-loop separately at 794513a for testing-strategy. Other ECC files retain their previous pins. This is independent of the staged patches.
- **Matt Pocock:** no file this fork uses changed after the pin.

Maintenance patches 03-17, including the monthly sync workflow (16-17), are not applied. Patch 18 is dropped: the verification-loop update it carried is applied by the separate pin above. They depend on each other and on the per-plugin rollout in 03-15, and they go in only after the Data pilot in the release gate below passes. Until then, sync by hand as above.

## Known red check

The `scan` check is not required. It fails on entries the policy scanner cannot assess: `mintlify` and `financial-advisors` (the scanner's token request returns HTTP 401), `security-guidance` (too large), `impeccable` (one oversized JSON file) and `taste-skill` (an mp4 file). These failures come from the scanner or the upstream plugins, not from files in this repository.
