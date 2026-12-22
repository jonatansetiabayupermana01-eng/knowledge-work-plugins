# Knowledge Work Plugins

> [!IMPORTANT]
> **This repository only hosts Anthropic's own plugins.** `.claude-plugin/marketplace.json` is not the list of all Claude plugins. Find plugins at [claude.ai/plugins](https://claude.ai/plugins) and submit yours at [claude.ai/directory/manage](https://claude.ai/directory/manage). Pull requests here are not actively maintained.

Plugins that turn Claude into a specialist for your role, team, and company. Built for [Claude Cowork](https://claude.com/product/cowork), also compatible with [Claude Code](https://claude.com/product/claude-code).

## About this fork

This is a community fork of [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), maintained by [jonatansetiabayupermana01-eng](https://github.com/jonatansetiabayupermana01-eng). The rest of this README follows the upstream README. This section lists what differs here. The note above describes the upstream repository; this fork also carries the plugins and skill changes below.

Start with the installed skill. The [maintenance guide](MAINTENANCE.md) lists upstream sources, required local rules and examples loaded only when needed. The [audit](metadata/skill-audit.json) tracks changes by file.

**New plugins.** Five plugins that are not in the upstream repository:

| Plugin | Skills |
|---|---|
| [academic-research](academic-research/README.md) | scientific-thinking-literature-review, scientific-db-openalex-database, scientific-db-pubmed-database, scientific-db-uspto-database, research, deep-research, research-ops, scholar-evaluation |
| [ai-engineering](ai-engineering/README.md) | agent-architecture-audit, agent-eval, eval-harness |
| [infrastructure](infrastructure/README.md) | deployment-patterns, docker-patterns, homelab-network-setup, homelab-network-readiness, homelab-pihole-dns, homelab-vlan-segmentation, homelab-wireguard-vpn, kubernetes-patterns, network-config-validation, network-interface-health, terraform-patterns |
| [multimedia](multimedia/README.md) | blender-motion-state-inspection, manim-video, remotion-video-creation, video-editing |
| [security](security/README.md) | agent-security-hardening, mcp-dependency-review, security-review, django-security, laravel-security, springboot-security |

**Changed upstream plugins.** Existing plugin directories and skill IDs stay intact. These plugins gained or updated skills:

| Plugin | New skills | Updated skills |
|---|---|---|
| [cowork-plugin-management](cowork-plugin-management/README.md) | writing-for-agents, retro, skill-stocktake | create-cowork-plugin |
| [data](data/README.md) | machine-learning, validate-model, pytorch-patterns, recsys-pipeline-architect, structured-text-extraction | validate-data, analyze, create-viz, data-visualization, statistical-analysis |
| [design](design/README.md) | frontend-design-direction, motion-foundations, motion-patterns, motion-advanced, extract-design-md | accessibility-review |
| [engineering](engineering/README.md) | api-design, benchmark, contract-first, database-migrations, mcp-server-patterns, prototype, python-testing, pr, conventional-commit-review, implement, implement-spec | documentation, architecture, code-review, debug, deploy-checklist, system-design, testing-strategy |
| [enterprise-search](enterprise-search/README.md) | — | search, search-strategy |
| [product-management](product-management/README.md) | wayfinder | sprint-planning, write-spec |
| [productivity](productivity/README.md) | decision-interview, handoff, planning, teach, to-questionnaire, prompt-enhancer | — |

**Using the additions.** Ask for a draft commit message or PR, or extract structured records from text. To explain a gap between reports, use `validate-data`. To run a manual workflow, use `/engineering:implement`, `/engineering:implement-spec`, `/cowork-plugin-management:retro` or `/cowork-plugin-management:skill-stocktake`. The plugins work independently of any external orchestrator.

**Data plugin.** Compared with upstream:

- **New skills:** `machine-learning` trains, tunes and compares models against baselines with cross-validation, with a comparison script. `validate-model` audits existing models for leakage, overfitting, split validity and metric errors, with a replay script. `pytorch-patterns` covers PyTorch modules and training loops, and `recsys-pipeline-architect` covers recommendation pipelines.
- **data-visualization:** updated with the storytelling-with-data guidance merged in: finding-first titles, direct labels, one highlighted comparison and a before-delivery checklist. It also adds chord, gauge and pair plot guidance, currency labels, and a `check_export.py` script that checks exported PNG and PDF charts.
- **analyze and create-viz:** built on the upstream workflows. `analyze` handles text answers and reports and routes chart work to `create-viz`, which applies the storytelling rules from `data-visualization`.
- **statistical-analysis:** routes model training to `machine-learning` and model checks to `validate-model`.

**Local knowledge (`knowledge-base/`).** Some skills keep the upstream SKILL.md as their base and add this fork's own knowledge in a `knowledge-base/` folder beside it. The name avoids clashing with folders upstream already uses, such as `references/` and `scripts/`, so syncs never overwrite it. It has two folders. `rules/` holds corrections to upstream lines and applies every time the skill runs; each rule names the exact upstream line it replaces. `my-reference/` holds additions that are read only when relevant; each file starts with a "Read when" line. A hook in each plugin (`hooks/hooks.json`) adds the rules and the list of "Read when" lines when Claude Code runs the skill, so SKILL.md needs no pointer lines. For a bot without hooks, `scripts/kb/kb_export.py` prints the same rules for its system prompt.

```text
data/skills/pytorch-patterns/
├── SKILL.md                         upstream guide
└── knowledge-base/
    ├── rules/                       always applied, e.g. weight-each-batch-by-its-loss-denominator.md
    └── my-reference/                read when relevant, e.g. cpu-step.md
```

**Sources and credits.** Added and extended skills adapt material from [Matt Pocock's skills](https://github.com/mattpocock/skills) and [ECC](https://github.com/affaan-m/ECC), both under the MIT License, and `extract-design-md` is modified from [Google Stitch](https://github.com/google-labs-code/stitch-skills) under Apache-2.0. The marketplace also lists Impeccable (Apache-2.0), Taste Skill (MIT) and Anthropic's financial advisors plugin as external entries pinned to a commit. [SKILL-SOURCES.md](SKILL-SOURCES.md) maps every changed skill to the pinned upstream file it draws on, and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) holds the licenses and credits. The original authors do not endorse this fork. See also the [changelog](CHANGELOG.md) and the [checks](evaluations/README.md).

**Updates.** A monthly workflow ([upstream-sync](.github/workflows/upstream-sync.yml)) updates 105 of the 109 skills from their sources and opens a draft pull request. Nothing is merged without review. [MAINTENANCE.md](MAINTENANCE.md#auto-sync) lists every skill by group.

- **Auto-sync, copied as is (50):** 27 Anthropic skills and 23 ECC and Matt Pocock skills that are identical to upstream. The 23 replaced seven combined skills on 2026-12-22; `implement`, `research` and `deep-research` also have a `knowledge-base/` folder.
- **Auto-sync, local patch re-applied (55):** 35 ECC and Matt Pocock skills, 19 Anthropic skills changed here and `extract-design-md` from Stitch. The local changes are stored as patches and applied again on top of the new upstream text. A skill whose patch conflicts, or whose checks fail after the update, stays unchanged and is named in the pull request for a manual merge.
- **Not auto-synced (4):** `prompt-enhancer`, `machine-learning` and `validate-model` are written here; `planning` keeps the fork text because its ECC source is a different skill.

<details>
<summary>Every skill by update group and source (109)</summary>

| Update | Source | Skills |
|---|---|---|
| Auto-sync, copied as is | Anthropic (27) | `build-dashboard`, `competitive-brief`, `cowork-plugin-customizer`, `design-critique`, `design-handoff`, `design-system`, `digest`, `explore-data`, `incident-response`, `knowledge-synthesis`, `memory-management`, `metrics-review`, `product-brainstorming`, `research-synthesis`, `roadmap-update`, `source-management`, `sql-queries`, `stakeholder-update`, `standup`, `start`, `synthesize-research`, `task-management`, `tech-debt`, `update`, `user-research`, `ux-copy`, `write-query` |
| Auto-sync, copied as is | ECC (19) | `conventional-commit-review`, `deep-research`, `django-security`, `homelab-network-readiness`, `homelab-network-setup`, `homelab-pihole-dns`, `homelab-vlan-segmentation`, `homelab-wireguard-vpn`, `laravel-security`, `motion-advanced`, `motion-foundations`, `motion-patterns`, `research-ops`, `scientific-db-openalex-database`, `scientific-db-pubmed-database`, `scientific-db-uspto-database`, `scientific-thinking-literature-review`, `security-review`, `springboot-security` |
| Auto-sync, copied as is | Matt Pocock (4) | `implement`, `implement-spec`, `pr`, `research` |
| Auto-sync, local patch re-applied | Anthropic (19) | `accessibility-review`, `analyze`, `architecture`, `code-review`, `create-cowork-plugin`, `create-viz`, `data-context-extractor`, `data-visualization`, `debug`, `deploy-checklist`, `documentation`, `search`, `search-strategy`, `sprint-planning`, `statistical-analysis`, `system-design`, `testing-strategy`, `validate-data`, `write-spec` |
| Auto-sync, local patch re-applied | ECC (27) | `agent-architecture-audit`, `agent-eval`, `agent-security-hardening`, `api-design`, `benchmark`, `blender-motion-state-inspection`, `contract-first`, `database-migrations`, `deployment-patterns`, `docker-patterns`, `eval-harness`, `frontend-design-direction`, `kubernetes-patterns`, `manim-video`, `mcp-dependency-review`, `mcp-server-patterns`, `network-config-validation`, `network-interface-health`, `python-testing`, `pytorch-patterns`, `recsys-pipeline-architect`, `remotion-video-creation`, `scholar-evaluation`, `skill-stocktake`, `structured-text-extraction`, `terraform-patterns`, `video-editing` |
| Auto-sync, local patch re-applied | Matt Pocock (8) | `decision-interview`, `handoff`, `prototype`, `retro`, `teach`, `to-questionnaire`, `wayfinder`, `writing-for-agents` |
| Auto-sync, local patch re-applied | Google Stitch (1) | `extract-design-md` |
| Not auto-synced: written in this fork | Own text; ECC credited where used (4) | `machine-learning`, `planning`, `prompt-enhancer`, `validate-model` |

`prompt-enhancer` is the owner's own text with no upstream source. `machine-learning`, `validate-model` and `planning` are fork guides that credit ECC material. Until 2026-12-22 seven skills combined several sources (`motion-design`, `commit-and-pr`, `implement`, `literature-review`, `research`, `homelab-network-setup`, `security-review`); each is now split into the upstream skills it drew on, listed in [SKILL-SOURCES.md](SKILL-SOURCES.md). External marketplace entries are not copied into this repository and are not in the table: `impeccable` (pbakaus/impeccable), `taste-skill` (Leonxlnx/taste-skill) and `financial-advisors` (anthropics/claude-for-financial-advisors), each pinned to a commit.

</details>

The rest of the Anthropic repository (other plugins, READMEs) is still merged by hand. A second monthly workflow ([upstream-license-check](.github/workflows/upstream-license-check.yml)) opens an issue when upstream licenses change or Anthropic has commits this fork lacks.

**Installing this fork.** The marketplace ID is `work-plugins`, because Claude Code reserves `knowledge-work-plugins` for Anthropic's own repository. Install plugins as `data@work-plugins` and so on; plugin and skill names are unchanged. Plugin READMEs copied unchanged from upstream still show `@knowledge-work-plugins`; use `@work-plugins` with this fork. Anthropic's `claude-for-financial-advisors` is listed as `financial-advisors`, because names starting with `claude-` are only allowed in Anthropic's own marketplace; it installs the same Anthropic plugin. The Cowork directory at claude.com/plugins installs the upstream versions. To get this fork's versions, use the Claude Code commands under [Getting Started](#getting-started), or register a local checkout from the directory that holds this README:

```bash
claude plugin marketplace add .
claude plugin install data@work-plugins
```

The plugins add no orchestrator, automatic dispatch, recurring job or background hook. The only scheduled jobs are this repository's GitHub workflows.

## Why Plugins

Cowork lets you set the goal and Claude delivers finished, professional work. Plugins let you go further: tell Claude how you like work done, which tools and data to pull from, how to handle critical workflows, and what slash commands to expose — so your team gets better and more consistent outcomes.

Each plugin bundles the skills, connectors, slash commands, and sub-agents for a specific job function. Out of the box, they give Claude a strong starting point for helping anyone in that role. The real power comes when you customize them for your company — your tools, your terminology, your processes — so Claude works like it was built for your team.

## Plugin Marketplace

We're open-sourcing 11 plugins built and inspired by our own work:

| Plugin | How it helps | Connectors |
|--------|-------------|------------|
| **[productivity](./productivity)** | Manage tasks, calendars, daily workflows, and personal context so you spend less time repeating yourself. | Slack, Notion, Asana, Linear, Jira, Monday, ClickUp, Microsoft 365 |
| **[sales](./sales)** | Research prospects, prep for calls, review your pipeline, draft outreach, and build competitive battlecards. | Slack, HubSpot, Close, Clay, ZoomInfo, Notion, Jira, Fireflies, Microsoft 365 |
| **[customer-support](./customer-support)** | Triage tickets, draft responses, package escalations, research customer context, and turn resolved issues into knowledge base articles. | Slack, Intercom, HubSpot, Guru, Jira, Notion, Microsoft 365 |
| **[product-management](./product-management)** | Write specs, plan roadmaps, synthesize user research, keep stakeholders updated, and track the competitive landscape. | Slack, Linear, Asana, Monday, ClickUp, Jira, Notion, Figma, Amplitude, Pendo, Intercom, Fireflies |
| **[marketing](./marketing)** | Draft content, plan campaigns, enforce brand voice, brief on competitors, and report on performance across channels. | Slack, Canva, Figma, HubSpot, Amplitude, Notion, Ahrefs, SimilarWeb, Klaviyo |
| **[legal](./legal)** | Review contracts, triage NDAs, navigate compliance, assess risk, prep for meetings, and draft templated responses. | Slack, Box, Egnyte, Jira, Microsoft 365 |
| **[finance](./finance)** | Prep journal entries, reconcile accounts, generate financial statements, analyze variances, manage close, and support audits. | Snowflake, Databricks, BigQuery, Slack, Microsoft 365 |
| **[data](./data)** | Query, visualize, and interpret datasets — write SQL, run statistical analysis, build dashboards, and validate your work before sharing. | Snowflake, Databricks, BigQuery, Definite, Hex, Amplitude, Jira |
| **[enterprise-search](./enterprise-search)** | Find anything across email, chat, docs, and wikis — one query across all your company's tools. | Slack, Notion, Guru, Jira, Asana, Microsoft 365 |
| **[bio-research](./bio-research)** | Connect to preclinical research tools and databases (literature search, genomics analysis, target prioritization) to accelerate early-stage life sciences R&D. | PubMed, BioRender, bioRxiv, ClinicalTrials.gov, ChEMBL, Synapse, Wiley, Owkin, Open Targets, Benchling |
| **[cowork-plugin-management](./cowork-plugin-management)** | Create new plugins or customize existing ones for your organization's specific tools and workflows. | — |

Install these directly from Cowork, browse the full collection here on GitHub, or build your own.

## Getting Started

### Cowork

Install plugins from [claude.com/plugins](https://claude.com/plugins/).

### Claude Code

```bash
# Add the marketplace first
claude plugin marketplace add jonatansetiabayupermana01-eng/knowledge-work-plugins

# Then install a specific plugin
claude plugin install sales@work-plugins
```

Once installed, plugins activate automatically. Skills fire when relevant, and slash commands are available in your session (e.g., `/sales:call-prep`, `/data:write-query`).

## How Plugins Work

Every plugin follows the same structure:

```
plugin-name/
├── .claude-plugin/plugin.json   # Manifest
├── .mcp.json                    # Tool connections
├── commands/                    # Slash commands you invoke explicitly
└── skills/                      # Domain knowledge Claude draws on automatically
```

- **Skills** encode the domain expertise, best practices, and step-by-step workflows Claude needs to give you useful help. Claude draws on them automatically when relevant.
- **Commands** are explicit actions you trigger (e.g., `/finance:reconciliation`, `/product-management:write-spec`).
- **Connectors** wire Claude to the external tools your role depends on — CRMs, project trackers, data warehouses, design tools, and more — via [MCP servers](https://modelcontextprotocol.io/).

Every component is file-based — markdown and JSON, no code, no infrastructure, no build steps.

## Making Them Yours

These plugins are generic starting points. They become much more useful when you customize them for how your company actually works:

- **Swap connectors** — Edit `.mcp.json` to point at your specific tool stack.
- **Add company context** — Drop your terminology, org structure, and processes into skill files so Claude understands your world.
- **Adjust workflows** — Modify skill instructions to match how your team actually does things, not how a textbook says to.
- **Build new plugins** — Use the `cowork-plugin-management` plugin or follow the structure above to create plugins for roles and workflows we haven't covered yet.

As your team builds and shares plugins, Claude becomes a cross-functional expert. The context you define gets baked into every relevant interaction, so leaders and admins can spend less time enforcing processes and more time improving them.

## Contributing

Pull requests to this repository are not actively maintained. To publish your own plugin, submit it at [claude.ai/directory/manage](https://claude.ai/directory/manage).
