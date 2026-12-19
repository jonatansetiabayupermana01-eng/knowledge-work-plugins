# Infrastructure

Plan deployments, containers, infrastructure as code and home networks. Check network configurations and interface symptoms.

Use the skills independently. External services or renderers are optional for planning and may be required to verify a real artifact. No tools are installed by this plugin.

## Changes in this fork

- **[deployment-patterns](skills/deployment-patterns/SKILL.md)** (adapted) — Design a deployment strategy, CI/CD promotion flow or recovery plan for a service release. Use for choosing how to deliver a change. Leave a routine pre-release checklist to the existing deploy-checklist skill when available.
- **[docker-patterns](skills/docker-patterns/SKILL.md)** (adapted) — Design or review Dockerfiles and Compose services, or diagnose local container networking, startup and storage issues. Use for container-specific work, including unexpected port exposure and missing persisted data.
- **[homelab-network-setup](skills/homelab-network-setup/SKILL.md)** (adapted) — Plan a home network or homelab with a gateway, switch, access points, address reservations, local DNS, VLANs or WireGuard remote access. Use for topology and migration decisions.
- **[kubernetes-patterns](skills/kubernetes-patterns/SKILL.md)** (adapted) — Review Kubernetes manifests or interpret workload failures from Pod events, probe results, resource limits, Service selectors and rollout status.
- **[network-config-validation](skills/network-config-validation/SKILL.md)** (adapted) — Review a proposed router or switch configuration diff before deployment for conflicting addresses, missing references, unintended reachability or administrator lockout.
- **[network-interface-health](skills/network-interface-health/SKILL.md)** (adapted) — Interpret Ethernet port and host interface counters for drops, CRC errors, speed or duplex mismatches, link flaps and unexpected throughput limits.
- **[terraform-patterns](skills/terraform-patterns/SKILL.md)** (adapted) — Review Terraform or OpenTofu modules, backend boundaries, state drift, provider changes and planned resource replacements. Use when interpreting infrastructure-as-code changes before apply.

See [source credits](THIRD-PARTY-NOTICES.md).
