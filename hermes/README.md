# Hermes add-ons

Plugins and skills for the owner's Hermes Agent bots are kept here, so the repository records what the bots run. These are Hermes add-ons, not Claude Code plugins: nothing in this folder is listed in the marketplace, and the repository checks do not load it.

The plan is that every bot skill comes from this repository: the owner's own skills are kept in `skills/`, and third-party skills are installed from their upstream at the pinned commit below.

## Plugins

Copied unchanged from upstream. The license file stays inside the folder.

| Add-on | Version | Upstream | Used by | Install |
|---|---|---|---|---|
| [advanced-delegation](plugins/advanced-delegation/) | 1.3.0 | [NousResearch/hermes-official-plugins at efc918e](https://github.com/NousResearch/hermes-official-plugins/tree/efc918ec5612d89ed4ef1788556b5a130f1c10ae/advanced-delegation), MIT | orchestrator, researcher | `hermes -p <profile> plugins install advanced-delegation` |

Plugins are stored per Hermes profile, so install into each profile that uses one, then restart the gateway (`systemctl --user restart hermes-gateway`).

## Own skills

Written for these bots and copied from them on 2026-12-23. Paths under `/opt/data` still work on the native install, where `/opt/data` links to `~/.hermes`. The old container path `/opt/hermes` has been replaced.

| Skill | Bot | Note |
|---|---|---|
| [aturan-bersama](skills/aturan-bersama/) | all except doc-editor | Rules shared by every bot (permissions, evidence, Slack files, host tools, notebooks, design systems). Each SOUL.md points to it in one line. |
| [edit-from-original](skills/edit-from-original/) | all | Copy the user's original file and edit the copy. |
| [storytelling-with-data](skills/storytelling-with-data/) | data-scientist | Companion to the Data skills for audience-facing charts. The export check needs a Python with PIL and PyMuPDF. |
| [riset-terarah](skills/riset-terarah/) | researcher | Focused research with a step budget and one notes file. |
| [docling-chapter-notes](skills/docling-chapter-notes/) | researcher | Notes from Docling output. |
| [design-hermes-bot](skills/design-hermes-bot/) | bot-creator | Building a new Hermes bot, with a safety audit. |
| [skill-catalog-audit](skills/skill-catalog-audit/) | bot-creator | Read-only audit of candidate skills. |
| [docker-management](skills/docker-management/) | docker-keeper | Containers, images, volumes and Compose. |
| [music-library-care](skills/music-library-care/) | musickeeper | Music inventory and verified edits. |
| [pilih-model](skills/pilih-model/) | none for now | Lets a bot change its own model. Not installed, because model changes now need the owner's approval. Its model list predates the 2026-12-22 model table. |

## Third-party skills

Not copied. Install them from upstream at the pinned commit.

| Skill | Bot | Upstream | License |
|---|---|---|---|
| impeccable | visual-designer | marketplace entry `impeccable` | Apache-2.0 |
| taste-skill | visual-designer | marketplace entry `taste-skill` | MIT |
| pyramid-audit, pyramid-presentation, pyramid-principle-core, pyramid-short-form, pyramid-source-integrity | visual-designer | marketplace entry `pyramid-principle` ([tyroneross/pyramid-principle at 313a4db](https://github.com/tyroneross/pyramid-principle/tree/313a4db5013bc5263c6a6f8b734ce7ec93858d8a/skills)). The plugin has four more pyramid skills that these refer to. | Apache-2.0 |
| logo-design | visual-designer | marketplace entry `logo-design` ([kaankiziltug/logo-design-skill at 9e92d67](https://github.com/kaankiziltug/logo-design-skill/tree/9e92d677c1c4b971c13f492d62d81a3de7d27442/skills/logo-design)) | MIT. The 1,432 library logos are their owners' trademarks. |
| canvas-design, doc-coauthoring | visual-designer | [anthropics/skills at 719bc4d](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills) | Apache-2.0. doc-coauthoring has no license file of its own; the repository README says its skills are Apache-2.0. |
| awwwards | visual-designer | [tponscr-debug/claude-skill-awwwards at d18aa0c](https://github.com/tponscr-debug/claude-skill-awwwards/tree/d18aa0c42b71fc60bc978b19de8e3181ab193ec5) | MIT according to its README. The repository has no license file. |
| cli-anything | engineer | marketplace entry `cli-anything` ([HKUDS/CLI-Anything at 34f5195](https://github.com/HKUDS/CLI-Anything/tree/34f519533bc175d2fe287ab8316b0dd99bb9cc43)). The repository also has a `hermes-skill` folder. | Apache-2.0. It writes and installs code, so check each generated CLI before use. |
| serving-llms-vllm, segment-anything-model, evaluating-llms-harness | none for now | [NousResearch/hermes-agent at 750c82d8, optional-skills/mlops](https://github.com/NousResearch/hermes-agent/tree/750c82d8c6ea29fe0d431cd71d4baef86692eb64/optional-skills/mlops). The old bot copies were edited versions of these. | MIT |

`audiocraft` is left out: the old copy names Orchestra Research as its author, but its source could not be confirmed.

## advanced-delegation routes

Gives `delegate_task` a `model_map` backend: the bot picks a named route per subagent. Both profiles use the same two routes, with `ringan` as the default:

```yaml
delegation:
  backend: model_map
  backends:
    model_map:
      options:
        - name: berat
          description: "Tugas teks agak berat: analisis, ringkasan panjang, penalaran."
          provider: custom
          model: ag/gemini-4-neon-high
        - name: ringan
          description: "Tugas teks ringan: cari, ringkas pendek, format."
          provider: custom
          model: ag/gemini-helium-high
      default: ringan
```

Each route also sets `base_url` to the same 9router endpoint as the bot (left out above). The route model names carry their effort level, so the routes set no `reasoning_effort`.

The plugin folder tree hash at the pinned revision is `59992a7fc36ecad47f95fbf1c960f545452606aa` (`git rev-parse efc918e:advanced-delegation` upstream).
