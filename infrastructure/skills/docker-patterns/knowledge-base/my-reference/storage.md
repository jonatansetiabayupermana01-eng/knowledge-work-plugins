# Finding the durable copy

Read when data seems lost or storage is about to change.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Trace one write before declaring data lost

**Type:** rule

**Rule:** Trace a sample record to the application's real data directory, match the mount to its source and check ownership. A named volume changes identity when the Compose project name changes, and a bind mount can hide the files beneath it; check both. On an authorized disposable stack, write a synthetic marker, recreate the service with the same storage and look for the marker, since a restart alone keeps the writable layer. For recovery, restore a backup to separate storage, compare the marker and record count, and leave the original volume untouched.

**Reason:** SKILL.md > Volume Strategies lists volume types but no way to prove where data lives or that it survives recreation.

**Trigger case:** none yet.

**Evidence:** none yet.
