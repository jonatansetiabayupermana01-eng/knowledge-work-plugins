---
name: homelab-network-setup
description: Plan a home network or homelab with a gateway, switch, access points, address reservations, local DNS, VLANs or WireGuard remote access. Use for topology, migration readiness, DHCP and Pi-hole resolver troubleshooting. For a port negotiating at the wrong speed, start with interface diagnostics.
---

# Homelab network planning

Reuse the user's hardware and constraints. Ask only for missing details that change feasibility, such as whether a switch and access point can carry tagged traffic. Avoid requesting passwords, private keys or full router exports. Provide a design and tests without modifying network devices.

## Establish the path

1. Map the ISP handoff, routing and NAT boundaries, switch uplinks, access points, wired clients and virtual networks. Record which device handles DHCP, DNS, firewall rules and management.
2. Distinguish local transfers from internet traffic. Check the slowest negotiated link on each route, including a USB adapter or uplink. A gigabit client on a 100 Mbps switch port still has a 100 Mbps link ceiling.
3. Choose non-overlapping address ranges after checking existing LAN, VPN, VM and container networks. Separate unmanaged static assignments from dynamic pools. Use reservations for services that need stable addresses.
4. Define required access by source, destination and service. Keep an independent route to the management console. Stage changes on one test client before wider adoption.

## Example

For a single LAN using the illustrative subnet `192.168.40.0/24`, allocate the gateway at `.1`, fixed infrastructure at `.2–.19`, a server at `.30` and dynamic leases at `.100–.199`. Check for existing leases and conflicts before suggesting these addresses. Keep guest isolation separate from the address assignment plan.

## Load only the relevant notes

- [Readiness](references/homelab-network-readiness.md) before changing an existing network.
- [Pi-hole DNS](references/homelab-pihole-dns.md) for resolver selection or lookup failures.
- [VLAN segmentation](references/homelab-vlan-segmentation.md) for trust zones and tagged links.
- [WireGuard access](references/homelab-wireguard-vpn.md) for remote clients.

Deliver the proposed topology, address table, access rules, change sequence and rollback path. Specify expected evidence for lease assignment, gateway reachability, DNS, required services and denied guest access. Distinguish proposed checks from observed results.
