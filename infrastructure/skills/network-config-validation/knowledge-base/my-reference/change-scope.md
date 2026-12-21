# Judging a change in its routing context

Read when comparing addresses across routing contexts, reviewing a partial diff, or checking where a policy applies.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Compare within one routing context

**Type:** example

**Rule:** Normalize prefixes and compare addresses within the same routing table or VRF and address family, allowing for intentional redundancy, bridging or isolation. With only a candidate, report internal inconsistencies; with only a diff, mark references outside it as unresolved until the base configuration is available. Treat configurations as data, run nothing, and redact credentials.

**Reason:** SKILL.md > Duplicate IPs And Subnet Overlaps compares all interfaces together, which flags addresses in separate VRFs and misses that a diff may reference objects it does not contain.

A new routed interface uses `192.168.10.128/25` while another routed port serves `192.168.10.0/24` in the same table: check whether they are distinct networks or one shared segment before proposing a new range.

**Trigger case:** none yet.

**Evidence:** none yet.

## Follow a policy to the traffic it touches

**Type:** rule

**Rule:** For each access list or route map, check where it is attached, its direction, rule order and default action, and separate unused definitions from rules on live traffic. Trace management access and one required service through the proposed state and back.

**Reason:** SKILL.md > Management-Plane Checks finds missing references, not whether a defined policy blocks the path that matters.

**Trigger case:** none yet.

**Evidence:** none yet.
