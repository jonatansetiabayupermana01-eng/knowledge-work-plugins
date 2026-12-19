# Kubernetes object checks

Use the relevant section with redacted manifests and events from the same revision. Keep credentials and Secret payloads out of evidence.

## Namespace and access

Match the workload's namespace with its Service, configuration references and service account. A Pod cannot mount a Secret from another namespace by naming it. If creation fails, look for an admission denial, exhausted ResourceQuota or an incompatible LimitRange before diagnosing scheduling. For tenant separation, check effective role bindings and enforced network policies as well as namespace names.

## ConfigMaps and Secrets

Keep ordinary settings in a ConfigMap and sensitive values in a Secret or approved external store. Base64 encoding provides no confidentiality. Check who can read the values, how they are protected at rest and which containers receive them.

Trace a changed key to its consumer. Environment variables reflect container startup. Projected files can update after a delay, but a `subPath` mount misses those updates. Verify whether the application rereads the file. For stale settings, compare revision identifiers and startup time without displaying values.

## Service and Ingress

Follow the request from host and path through the intended Ingress class and controller to the backend Service and ready endpoints. Check TLS host coverage and path matching separately. The Ingress backend names a Service port. The Service's `targetPort` resolves to the workload listener.

For example, if the Service exposes port 80 and forwards to 8080, point the Ingress at Service port 80. If a direct Service request succeeds, compare the controller's routing evidence with the requested host and path before changing the Pod.

## Jobs and CronJobs

For a Job, inspect completion and failure conditions, retry count, `backoffLimit`, deadline and Pod restart policy (`Never` or `OnFailure`). Verify that retries cannot duplicate durable writes. Preserve failure evidence before history limits or cleanup remove it.

For a CronJob, check schedule, time zone, suspension, start deadline, overlap policy and last scheduled time. A 15-minute run on a 10-minute schedule with `Forbid` can miss the next start while the previous Job is active. Compare scheduled and actual timestamps. Protect each reporting period with an idempotent write even when overlap is forbidden.
