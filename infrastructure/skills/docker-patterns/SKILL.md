---
name: docker-patterns
description: Design or review Dockerfiles and Compose services, or diagnose local container networking, startup and storage issues. Use for container-specific work, including unexpected port exposure and missing persisted data.
---

# Docker and Compose

Start with the intended callers, service names, container ports, persistent paths and host platform. Read the relevant Dockerfile, Compose fragments and redacted errors. Keep secret values out of the report. Provide a proposed diff or diagnosis without starting services or removing volumes.

## Trace one request and one write

1. Identify which process initiates the connection. Another container on the same Compose network normally uses the service name and container port. Host access depends on the published address and host port. A browser uses addresses reachable from the browser's machine.
2. Check the application's listening address, health check and dependency readiness separately. Startup order alone cannot guarantee a working database. Use bounded reconnects for transient startup failures.
3. Trace one durable write from the application path to its volume or bind mount. Check ownership and whether a mount hides image contents. Separate rebuildable cache from durable records. Name a restore check before proposing storage changes.
4. For builds, inspect the context exclusions, dependency lock, base image provenance and final runtime stage. Keep build credentials out of layers. Prefer a non-root process and narrow mounts. Flag privileged mode or a mounted engine socket for explicit justification.

For unexpected overrides, unreachable peers or missing data, follow the [build, network and storage checks](references/compose-checks.md).

## Example and check

For a host-only web preview, this fragment publishes host port 8080 to container port 8000.

```yaml
services:
  web:
    build: .
    ports:
      - "127.0.0.1:8080:8000"
```

This assumes normal Compose bridge networking. For host networking, inspect the host listener directly. In the example the application must accept connections on its container network interface. A peer service on the same network uses `web:8000`. A phone cannot use the host's loopback address to reach this preview.

For trusted projects, a local `docker compose config --quiet` check validates the Compose model. Check runtime reachability and persistence separately on an authorized disposable stack. Report which checks ran, what the caller saw and any missing evidence.
