# Hermes add-ons

Plugins and skills installed on the owner's Hermes Agent bots are kept here, so the repository records what the bots run. These are Hermes add-ons, not Claude Code plugins: nothing in this folder is listed in the marketplace, and the repository checks do not load it.

Each add-on is copied unchanged from its upstream at the pinned revision. Its own license file stays inside its folder.

| Add-on | Type | Version | Upstream | Used by | Install |
|---|---|---|---|---|---|
| [advanced-delegation](plugins/advanced-delegation/) | plugin | 1.3.0 | [NousResearch/hermes-official-plugins at efc918e](https://github.com/NousResearch/hermes-official-plugins/tree/efc918ec5612d89ed4ef1788556b5a130f1c10ae/advanced-delegation), MIT | orchestrator, researcher | `hermes -p <profile> plugins install advanced-delegation` |

Plugins are stored per Hermes profile, so install into each profile that uses one, then restart the gateway (`systemctl --user restart hermes-gateway`).

## advanced-delegation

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

The folder tree hash at the pinned revision is `59992a7fc36ecad47f95fbf1c960f545452606aa` (`git rev-parse efc918e:advanced-delegation` upstream).
