# Change readiness

Record the current gateway, DHCP ranges, lease lifetime, DNS sources, port assignments, firmware capabilities and any remote-only management dependency. Preserve a private recovery copy and confirm the user has a working local management path. Avoid changing the only connection used to administer the network.

Plan one reversible change at a time. Prepare a test port or SSID, move one client, compare its lease and service access with the baseline, then consider migration of the next group. Keep the previous settings available until clients have renewed and key services still work.

If the test client loses management access, obtains an unexpected lease or can reach a prohibited service, pause the rollout. Identify which prior setting restores the test path. Record who can restore it and how to confirm recovery.
