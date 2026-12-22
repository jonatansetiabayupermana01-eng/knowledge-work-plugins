# Readiness before VLAN, DNS or VPN changes

Read when the plan adds VLANs, a local DNS resolver such as Pi-hole, or remote VPN access to an existing network.

Summarized from ECC `homelab-network-readiness` (MIT, pinned 5c9d7b2), which this skill absorbed on 2026-12-22. No failure has been recorded yet, so this entry is ranked Needs a case.

**Type:** checklist

- **First answer read-only:** inventory, risks, staged plan, validation and rollback. Give router, firewall, VLAN, DHCP or VPN commands only after the platform and a rollback path are confirmed.
- **Never expose** gateway admin, DNS resolvers, SSH, NAS consoles or VPN management to the internet.
- **Console access:** require same-room or out-of-band access before changing management VLANs, trunks, default firewall policy or DHCP and DNS.
- **Inventory:** internet edge (bridged or routing ISP router), gateway roles, switch port types, SSID-to-network mapping, existing subnets and VPN conflicts, current DHCP and DNS server, management path after the change, local recovery.
- **Trust zones:** trusted, servers, IoT (internet plus explicit exceptions), guest (internet only), management (trusted admin devices only), VPN (same or narrower than trusted).
- **VLAN check:** gateway routes between VLANs with rules, switch handles tagged and untagged ports, APs map SSIDs to VLANs, the operator knows which port they are on.
- **DNS:** reserve the resolver's address, test public and `home.arpa` lookups, keep a fallback resolver, change one client or VLAN first, check captive portals, work VPNs and firmware updates.
- **VPN:** decide what the VPN may reach before generating keys; forward a port only to a patched VPN endpoint; check CGNAT and dynamic DNS; keys must be revocable per peer.

**Evidence:** none yet.
