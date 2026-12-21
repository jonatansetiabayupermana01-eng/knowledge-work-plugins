# Following one connection

Read when a service, host or browser cannot reach another service.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Who is calling, and from where

**Type:** example

**Rule:** Start from the process that opens the connection. A container on the same network uses the service name and container port; the host uses the published address and port; a browser uses an address reachable from its own machine. Check the listening interface, health check and readiness separately, and use bounded reconnects for startup failures.

**Reason:** SKILL.md > Service Discovery covers container-to-container names only, so browser and host failures get misread as DNS problems.

| Symptom | Compare |
|---|---|
| Browser reaches the web app, API calls fail | Browser-visible URL versus the internal service name |
| Name resolves, connection fails | Container port, listening interface, readiness |
| Works in development, fails in deployment | Target, override files, runtime user, mounts |

With `ports: ["127.0.0.1:8080:8000"]`, the app must listen on its container interface, a peer uses `web:8000`, and a phone cannot reach the host's loopback.

**Trigger case:** none yet.

**Evidence:** none yet.
