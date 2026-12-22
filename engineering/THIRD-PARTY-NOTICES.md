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

## Adapted guidance in this plugin

- [engineering/api-design](skills/api-design/SKILL.md) — adapted - [ECC · api-design](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/api-design/SKILL.md)
- [engineering/architecture](skills/architecture/SKILL.md) — extended - [ECC · architecture-decision-records](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/architecture-decision-records/SKILL.md), [Matt · domain-modeling](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/domain-modeling/SKILL.md)
- [engineering/benchmark](skills/benchmark/SKILL.md) — adapted - [ECC · benchmark](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/benchmark/SKILL.md)
- [engineering/code-review](skills/code-review/SKILL.md) — extended - [Matt · code-review](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/code-review/SKILL.md), [ECC · change-impact](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/change-impact/SKILL.md), [ECC · postgres-patterns](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/postgres-patterns/SKILL.md), [ECC · python-patterns](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/python-patterns/SKILL.md)
- [engineering/contract-first](skills/contract-first/SKILL.md) — adapted - [ECC · contract-first](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/contract-first/SKILL.md)
- [engineering/database-migrations](skills/database-migrations/SKILL.md) — adapted - [ECC · database-migrations](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/database-migrations/SKILL.md)
- [engineering/debug](skills/debug/SKILL.md) — extended - [Matt · diagnosing-bugs](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/diagnosing-bugs/SKILL.md)
- [engineering/deploy-checklist](skills/deploy-checklist/SKILL.md) — extended - [ECC · canary-watch](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/canary-watch/SKILL.md)
- [engineering/mcp-server-patterns](skills/mcp-server-patterns/SKILL.md) — adapted - [ECC · mcp-server-patterns](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/mcp-server-patterns/SKILL.md)
- [engineering/prototype](skills/prototype/SKILL.md) — adapted - [Matt · prototype](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/prototype/SKILL.md)
- [engineering/python-testing](skills/python-testing/SKILL.md) — adapted - [ECC · python-testing](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/python-testing/SKILL.md)
- [engineering/system-design](skills/system-design/SKILL.md) — extended - [Matt · codebase-design](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/codebase-design/SKILL.md), [ECC · content-hash-cache-pattern](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/content-hash-cache-pattern/SKILL.md), [ECC · search-first](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/search-first/SKILL.md)
- [engineering/testing-strategy](skills/testing-strategy/SKILL.md) — extended - [Matt · tdd](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/tdd/SKILL.md), [ECC · tdd-workflow](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/tdd-workflow/SKILL.md), [ECC · verification-loop](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/verification-loop/SKILL.md)
- [engineering/pr](skills/pr/SKILL.md) — copied — [Matt · pr](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/pr/SKILL.md), [Matt · pr/CREDITS.md](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/pr/CREDITS.md), [HumanLayer · show-me](https://github.com/humanlayer/skills/blob/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329/plugins/show-me/skills/show-me/SKILL.md)
- [engineering/conventional-commit-review](skills/conventional-commit-review/SKILL.md) — copied — [ECC · conventional-commit-review](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/conventional-commit-review/SKILL.md)
- [engineering/implement](skills/implement/SKILL.md) — copied, with knowledge base — [Matt · implement](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/implement/SKILL.md)
- [engineering/implement-spec](skills/implement-spec/SKILL.md) — copied — [Matt · implement-spec](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/implement-spec/SKILL.md)
- [engineering/documentation](skills/documentation/SKILL.md) — extended — [ECC · codebase-onboarding](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/codebase-onboarding/SKILL.md)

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
