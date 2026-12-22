# Third-party notices

This community fork retains the original repository license and file-level notices. The additions adapt selected methods, examples and guidance from the MIT- and Apache-2.0-licensed projects below. This fork uses 36 ECC and Matt Pocock guide bodies under MIT, with local headers, priority instructions and selected companion files. See the source map. The source map identifies the specific revisions. The original authors do not endorse this fork.

The recommendation design also credits [mturac](https://github.com/mturac/recsys-pipeline-architect) for the pipeline pattern described by ECC. ECC credits linus707 for frontend design direction, jeff for motion guidance and oh-my-agent-check for the architecture diagnostic. The three Data fixes come from the owner's v4.4.1 archive. Its SHA-256 is `a07a7eb2e99f9a35fcef9df8a2943a8f09796c8b7650b98c00f1fa47c0c6d3dd`.

## mattpocock/skills

```text
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## affaan-m/ECC

```text
MIT License

Copyright (c) 2026 Affaan Mustafa

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## HumanLayer

Matt Pocock’s PR guide credits Dex Horthy and HumanLayer for the [show-me template](https://github.com/humanlayer/skills/blob/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329/plugins/show-me/skills/show-me/SKILL.md). The engineering `pr` skill copies that guide with its CREDITS.md.

```text
MIT License

Copyright (c) 2026 HumanLayer

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## google-labs-code/stitch-skills

The design extract-design-md skill is modified from [Stitch extract-design-md](https://github.com/google-labs-code/stitch-skills/blob/10b1e077b1f59054af29a3bce87988741f4784e3/plugins/stitch-design/skills/extract-design-md/SKILL.md), licensed under the Apache License 2.0. The full license text ships with the skill in `design/skills/extract-design-md/LICENSE`. The upstream repository has no NOTICE file. SKILL.md carries the upstream text with a local header, recorded in its first comment; the tool-neutral output paths and hand-off steps live in `knowledge-base/rules/`, which the design plugin's hook adds when the skill runs. The script, tests, references and example are unmodified.

## External marketplace entries

These plugins are listed in the marketplace and installed from their own repositories at the pinned commit. No files are copied into this fork, so their licenses, notices and asset credits ship with them.

- `financial-advisors`: [anthropics/claude-for-financial-advisors](https://github.com/anthropics/claude-for-financial-advisors/tree/0ceaf1ff51be94415f5e0a8ccae81b5eb20e55b7), Apache-2.0. Listed under this name because `claude-` names are reserved outside Anthropic's own marketplace.
- `impeccable`: [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/46fe6de8d5e75961bf8c950f2b6126ca9044c7a6/plugin), Apache-2.0. Its NOTICE.md credits ehmo's platform-design-skills (MIT) and fonts and consent rules used by its browser extension.
- `taste-skill`: [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/tree/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb), MIT, copyright 2026 Leonxlnx. Example photos carry their own licenses, listed in the repository's credits files.
- `cli-anything`: [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything/tree/34f519533bc175d2fe287ab8316b0dd99bb9cc43/cli-anything-plugin), Apache-2.0. The plugin writes and installs code for each application it wraps.
- `pyramid-principle`: [tyroneross/pyramid-principle](https://github.com/tyroneross/pyramid-principle/tree/313a4db5013bc5263c6a6f8b734ce7ec93858d8a), Apache-2.0, by Tyrone Ross.
- `logo-design`: [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill/tree/9e92d677c1c4b971c13f492d62d81a3de7d27442), MIT, copyright 2026 kaankiziltug. Its TRADEMARKS.md states that the 1,432 reference logos in the library are their owners' trademarks and are not covered by the MIT license.

Entries below with a subfolder path install only that folder, so the repository's LICENSE and NOTICE files are not part of the installed copy. Their license and copyright are recorded here, with a link to the full text at the pinned commit.

- `skillspector`: [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector/tree/507556b02a3025923859f9e6bc3b539d46ef8c4e/skills/skill-inspector), Apache-2.0 ([LICENSE](https://github.com/NVIDIA/SkillSpector/blob/507556b02a3025923859f9e6bc3b539d46ef8c4e/LICENSE)), copyright 2026 NVIDIA CORPORATION & AFFILIATES. The repository has no NOTICE file.
- `skillevaluator`: [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator/tree/29deb79c358789b415f474922db81139fb5b1f3e/skills/skillevaluator), Apache-2.0 ([LICENSE](https://github.com/NVIDIA/SkillEvaluator/blob/29deb79c358789b415f474922db81139fb5b1f3e/LICENSE)), copyright 2026 NVIDIA CORPORATION & AFFILIATES. Its [NOTICE](https://github.com/NVIDIA/SkillEvaluator/blob/29deb79c358789b415f474922db81139fb5b1f3e/NOTICE) reads: "SkillEvaluator. Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved. This product includes software developed by NVIDIA CORPORATION & AFFILIATES."
- `cloudflare-security-audit`: [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/tree/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/skills/security-audit), MIT ([LICENSE](https://github.com/cloudflare/security-audit-skill/blob/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/LICENSE)), copyright 2025-2026 Cloudflare, Inc.
- `kdense-statsmodels`, `kdense-shap`, `kdense-polars`, `kdense-pymc`, `kdense-networkx`, `kdense-sympy`: [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/e4e38c16181e688f379e7fbe287a9fae882b447d/skills), MIT ([LICENSE](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/LICENSE.md)), copyright 2025 K-Dense Inc. The `license:` line in each SKILL.md names the license of the Python library the skill documents, not of the skill text.
- `wshobson-stride-analysis-patterns`, `wshobson-security-requirement-extraction`: [wshobson/agents](https://github.com/wshobson/agents/tree/9b7e23a38c2224c4e5d04bcda73b690a529f9e97/plugins/security-scanning/skills), MIT ([LICENSE](https://github.com/wshobson/agents/blob/9b7e23a38c2224c4e5d04bcda73b690a529f9e97/LICENSE)), copyright 2024 Seth Hobson.

## Hermes add-ons

- `advanced-delegation`: [NousResearch/hermes-official-plugins](https://github.com/NousResearch/hermes-official-plugins/tree/efc918ec5612d89ed4ef1788556b5a130f1c10ae/advanced-delegation), MIT ([LICENSE](hermes/plugins/advanced-delegation/LICENSE)), copyright 2026 Nous Research. Copied unchanged into [hermes/plugins/advanced-delegation](hermes/plugins/advanced-delegation/).
