# Local rules: network-interface-health

This file keeps the fork's own version of this skill, used until 2026-12-20. SKILL.md now carries the upstream text from ECC (MIT). These rules add to that text. Where the two differ, follow these rules.

## Interface health

Identify the actual interface, peer port, expected link rate, symptom window and traffic direction. Use two timestamped snapshots from both ends where available. On Linux, read-only evidence can include `ip -s link show dev eth0`, `ethtool eth0` and `ethtool -S eth0` when the interface is named eth0. Keep counters scoped to their own interface.

### Interpret changes

Compute the difference between samples and divide by elapsed seconds for a rate. Convert compatible units first. If the interface reset, the counter wrapped or the measurements cannot be aligned, establish a new baseline. With one snapshot, report the current state and request a second sample before claiming a trend. Avoid adding a total error count to the subcounts already included in it.

| Pattern | First comparison |
|---|---|
| Rising receive CRC errors | Compare the peer transmitter, cable or optics and negotiation at both ends |
| Increasing transmit drops with stable CRC | Compare bursts, queue utilization, egress capacity and policy |
| Link flaps | Align timestamps with the peer log, driver reset and power events |
| Stable 100 Mbps on a gigabit-capable host | Check the peer's advertised modes, switch port rating, cabling and adapter path |

### Example and output

A receive CRC counter moves from 400 to 460 over 120 seconds. That is 0.5 new errors per second. The total of 460 alone cannot show when the problem started. Compare with traffic volume and the other end before assigning a cause.

Return the observations, likely causes in order, one discriminating check and a repeat measurement under comparable load. Avoid resetting counters or changing negotiation during evidence collection.
