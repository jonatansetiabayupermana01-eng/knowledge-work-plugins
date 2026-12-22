# Third-party notices

This community fork retains the original repository license and file-level notices. The additions adapt selected methods, examples and guidance from the MIT-licensed projects below. This fork uses 36 ECC and Matt Pocock guide bodies under MIT, with local headers, priority instructions and selected companion files. See the source map. The source map identifies the specific revisions. The original authors do not endorse this fork.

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

## K-Dense-AI/scientific-agent-skills

The four `knowledge-base/my-reference/` entries of `statistical-analysis` summarize, in this fork's own words, K-Dense skills `statistical-power`, `statistical-analysis` and `experimental-design` at commit e4e38c16181e688f379e7fbe287a9fae882b447d.

```text
MIT License

Copyright (c) 2025 K-Dense Inc.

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

## Adapted guidance in this plugin

- [data/analyze](skills/analyze/SKILL.md) — restored — data-integrated-v4.4.1.zip
- [data/data-visualization](skills/data-visualization/SKILL.md) — restored — data-integrated-v4.4.1.zip
- [data/machine-learning](skills/machine-learning/SKILL.md) — extended - [ECC · mle-workflow](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/mle-workflow/SKILL.md), [ECC · ml-adoption-playbook](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/ml-adoption-playbook/SKILL.md)
- [data/pytorch-patterns](skills/pytorch-patterns/SKILL.md) — adapted - [ECC · pytorch-patterns](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/pytorch-patterns/SKILL.md)
- [data/recsys-pipeline-architect](skills/recsys-pipeline-architect/SKILL.md) — adapted - [ECC · recsys-pipeline-architect](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/recsys-pipeline-architect/SKILL.md)
- [data/validate-model](skills/validate-model/SKILL.md) — extended - [ECC · mle-workflow](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/mle-workflow/SKILL.md)
- [data/structured-text-extraction](skills/structured-text-extraction/SKILL.md) — adapted — [ECC · regex-vs-llm-structured-text](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/regex-vs-llm-structured-text/SKILL.md)
- [data/validate-data](skills/validate-data/SKILL.md) — extended — [ECC · metric-reconciliation](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/metric-reconciliation/SKILL.md), [ECC · bridge_check.py](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/metric-reconciliation/scripts/bridge_check.py)
- [data/statistical-analysis](skills/statistical-analysis/SKILL.md) — unchanged guide, four knowledge-base entries summarized from [K-Dense · statistical-power](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/statistical-power/SKILL.md), [K-Dense · statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/statistical-analysis/SKILL.md), [K-Dense · experimental-design](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/experimental-design/SKILL.md)
