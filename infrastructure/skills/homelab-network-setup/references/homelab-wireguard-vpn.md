# WireGuard remote access

Identify which remote peer needs which local services. Check for overlapping home and remote subnets, endpoint reachability, upstream NAT and any carrier-grade NAT. Keep private keys on their own devices. Record peer labels and intended address ranges only.

Choose split routing for specific local destinations or full routing when all client traffic should use the home gateway. For full routing, account for IPv4, IPv6, DNS and gateway capacity. Review each peer's allowed prefixes, return routing and firewall policy separately. A tunnel handshake confirms neither correct routing nor service access.

Plan a test from an external connection. Check the handshake, destination route, permitted service, local name resolution, expected public egress and denial of unrelated management access. For a lost client, identify the individual peer to revoke and the check that confirms loss of access.
