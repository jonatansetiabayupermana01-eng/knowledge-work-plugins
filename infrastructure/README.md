# Infrastructure

Plan deployments, containers, infrastructure as code and home networks. Check network configurations and interface symptoms.

Use the skills independently. External services or renderers are optional for planning and may be required to verify a real artifact. No tools are installed by this plugin.

## Installation

Run from the marketplace root.

```bash
claude plugin marketplace add .
claude plugin install infrastructure@knowledge-work-plugins
```

## Skill guide

| Skill | When to use it |
|---|---|
| [deployment-patterns](skills/deployment-patterns/SKILL.md) | Design a deployment strategy, CI/CD promotion flow or recovery plan for a service release. |
| [docker-patterns](skills/docker-patterns/SKILL.md) | Design or review Dockerfiles and Compose services, or diagnose local container networking, startup and storage issues. |
| [homelab-network-setup](skills/homelab-network-setup/SKILL.md) | Plan a home network or homelab with a gateway, switch, access points, address reservations, local DNS, VLANs or WireGuard remote access. |
| [kubernetes-patterns](skills/kubernetes-patterns/SKILL.md) | Review Kubernetes manifests or diagnose Pod failures, rollouts, resource limits, Service and Ingress routing, namespace configuration, ConfigMaps, Secrets, Jobs and CronJobs. |
| [network-config-validation](skills/network-config-validation/SKILL.md) | Review a proposed router or switch configuration or diff before deployment for conflicting addresses, missing references, unintended reachability or administrator lockout. |
| [network-interface-health](skills/network-interface-health/SKILL.md) | Interpret Ethernet port and host interface counters for drops, CRC errors, speed or duplex mismatches, link flaps and unexpected throughput limits. |
| [terraform-patterns](skills/terraform-patterns/SKILL.md) | Review Terraform or OpenTofu modules, backend boundaries, state drift, provider changes and planned resource replacements. |

See [source credits](THIRD-PARTY-NOTICES.md).
