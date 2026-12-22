# Specs with many dependent tickets

Read when the spec comes with several tickets that block each other.

Summarized from Matt Pocock's `implement-spec` (MIT, pinned 349eb10), which this skill absorbed on 2026-12-22. No failure has been recorded yet, so this entry is ranked Needs a case.

**Type:** reference

- **Task graph:** the tickets are not a list of steps. Their blocking links form a graph, and the frontier is the set of tickets whose blockers are done. Work from the frontier, and recompute it after each ticket.
- **One context per ticket:** where subagents are available, give each ticket a fresh one, started with pointers to the spec, the ticket and earlier commits rather than copied text. Keep exploration notes in one shared file outside the repo so later tickets reuse them.
- **Isolation:** each ticket on its own branch or worktree based on the integration branch; bring the integration branch tip into it before reporting done.
- **Review:** after the last ticket, run code-review on the combined result and fix its findings in one pass.
- **Clean up** worktrees afterwards.

The local rule on commits still applies: branches, merges, pushes and pull requests wait for the user.

**Evidence:** none yet.
