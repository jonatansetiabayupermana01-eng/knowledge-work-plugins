---
name: kubernetes-patterns
description: Review Kubernetes manifests or diagnose Pod failures, rollouts, resource limits, Service and Ingress routing, namespace configuration, ConfigMaps, Secrets, Jobs and CronJobs.
---

# Kubernetes workloads

Identify cluster context, namespace, revision, workload type and expected traffic. Use supplied manifests and sanitized observations. Never infer the target from the default context or request raw Secret objects. Keep investigation read-only.

## Follow the failure

| Observation | Distinguishing evidence |
|---|---|
| Pod remains Pending | Scheduling events, resource requests versus allocatable capacity, affinity, taints and volume binding |
| Container restarts | Previous termination reason, exit status, previous logs, startup and liveness probe events |
| Pod runs but receives no traffic | Ready condition, Service selector against Pod labels, EndpointSlice readiness, target port and network policy |
| Rollout stalls | Desired versus available replicas, surge capacity, image pull events, shutdown time and readiness |

Separate startup, liveness and readiness. A startup probe protects slow initialization. A readiness failure should remove an instance from regular service traffic. A liveness failure can cause a restart. Avoid tying liveness to a shared dependency outage that restarting the process cannot resolve.

For configuration changes, traffic routing or batch failures, use the relevant section of [Kubernetes object checks](../references/object-checks.md).

## Example

For an import worker whose initialization normally takes up to 75 seconds, a startup probe scheduled every 5 seconds with 20 consecutive failures provides a nominal 100-second budget. Check observed startup times, timeout and cluster load before choosing values. For a service that also handles requests, test readiness separately after startup.

## Review and verify

Check the workload's service account, required RBAC verbs, mounted secrets, image version, requests and limits. For CPU utilization autoscaling, verify relevant CPU requests exist. For voluntary disruptions, compare the disruption budget with the replica count.

Return the affected object and field, observed evidence, smallest proposed change, and a verification step. On a test rollout check readiness, restart counts and a representative request under normal and degraded conditions. Leave unobserved outcomes open.
