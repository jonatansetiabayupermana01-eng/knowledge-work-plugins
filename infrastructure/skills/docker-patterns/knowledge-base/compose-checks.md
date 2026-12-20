# Compose checks

## Confirm what was built

Identify the project name, Compose files in merge order, active profiles and selected build target. Compare the resulting ports, mounts and command with the intended environment. A development override can expose a debugger or mask files copied into the image. Review redacted fields only.

For reproducible builds, check the base image digest, platform, dependency lock and build context. Exclude local secrets, caches and unrelated outputs with `.dockerignore`. Pass private build inputs through secret mounts. Keep compilers and development dependencies in the builder stage. Verify the final stage contains the runtime files and that its user can write only to intended locations.

## Follow a connection

| Symptom | Evidence to compare |
|---|---|
| Browser reaches the web app but API calls fail | Browser-visible URL versus internal Compose service name |
| API cannot resolve the database | Service name, aliases and overlapping networks |
| Name resolves but connection fails | Container port, listening interface, readiness and retry timing |
| Development works but deployment fails | Selected target, override files, runtime user and mounted paths |

For example, a web service and API can share a front network while the API and database share a back network. The API connects to the database service on its container port. Leave the database port unpublished if only that network needs it.

## Identify the durable copy

Trace a sample record to the application's actual data directory. Match the mount destination to its source and verify ownership. A named volume can change identity when the Compose project name changes. A bind mount can hide the files beneath its destination. Check both before concluding data was lost.

For an authorized disposable test, record a synthetic marker, recreate the service with the same storage and verify the marker. A restart alone can preserve the container's writable layer. For recovery, restore a backup to separate storage and compare the marker and record count. Keep the original volume untouched.
