# Target, traffic and probes

Read when choosing which cluster to inspect, or when a Pod runs but receives no traffic.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Name the cluster and stay read-only

**Type:** rule

**Rule:** Confirm the cluster context, namespace, revision and workload from what the user supplied; never take the target from the default context, and never request raw Secret objects. Keep the investigation read-only.

**Reason:** SKILL.md > Debugging gives `kubectl` commands without saying which cluster they hit, and the default context may be production.

**Trigger case:** none yet.

**Evidence:** none yet.

## A running Pod that gets no traffic

**Type:** example

**Rule:** Check the Ready condition, the Service selector against Pod labels, EndpointSlice readiness, the target port and network policy. Follow a request from host and path through the Ingress class to the Service port, then from `targetPort` to the listener. Do not tie liveness to a shared dependency that a restart cannot fix.

**Reason:** SKILL.md > Probes — Liveness, Readiness, Startup and `references/networking.md` show the manifests but not the order to check them in.

If the Service exposes port 80 and forwards to 8080, the Ingress points at Service port 80. If a direct Service request works, compare the controller's routing with the requested host and path before changing the Pod.

**Trigger case:** none yet.

**Evidence:** none yet.
