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

## Adapted guidance in this plugin

- [infrastructure/deployment-patterns](skills/deployment-patterns/SKILL.md) — adapted - [ECC · deployment-patterns](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/deployment-patterns/SKILL.md)
- [infrastructure/docker-patterns](skills/docker-patterns/SKILL.md) — adapted - [ECC · docker-patterns](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/docker-patterns/SKILL.md)
- [infrastructure/homelab-network-setup](skills/homelab-network-setup/SKILL.md) — copied - [ECC · homelab-network-setup](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/homelab-network-setup/SKILL.md)
- [infrastructure/homelab-network-readiness](skills/homelab-network-readiness/SKILL.md) — copied - [ECC · homelab-network-readiness](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/homelab-network-readiness/SKILL.md)
- [infrastructure/homelab-pihole-dns](skills/homelab-pihole-dns/SKILL.md) — copied - [ECC · homelab-pihole-dns](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/homelab-pihole-dns/SKILL.md)
- [infrastructure/homelab-vlan-segmentation](skills/homelab-vlan-segmentation/SKILL.md) — copied - [ECC · homelab-vlan-segmentation](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/homelab-vlan-segmentation/SKILL.md)
- [infrastructure/homelab-wireguard-vpn](skills/homelab-wireguard-vpn/SKILL.md) — copied - [ECC · homelab-wireguard-vpn](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/homelab-wireguard-vpn/SKILL.md)
- [infrastructure/kubernetes-patterns](skills/kubernetes-patterns/SKILL.md) — adapted - [ECC · kubernetes-patterns](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/kubernetes-patterns/SKILL.md)
- [infrastructure/network-config-validation](skills/network-config-validation/SKILL.md) — adapted - [ECC · network-config-validation](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/network-config-validation/SKILL.md)
- [infrastructure/network-interface-health](skills/network-interface-health/SKILL.md) — adapted - [ECC · network-interface-health](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/network-interface-health/SKILL.md)
- [infrastructure/terraform-patterns](skills/terraform-patterns/SKILL.md) — adapted - [ECC · terraform-patterns](https://github.com/affaan-m/ECC/blob/5c9d7b2f71b99dfc99c86f7a1cca25ac32156ff9/skills/terraform-patterns/SKILL.md)
