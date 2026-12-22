# Validate a disposable stack

- Separate build tools from runtime files. Copy manifests before changing source layers. Check the ignore file excludes credentials, local caches and unrelated data. Use build secret mounts for private dependencies and inspect the final image history for accidental exposure without printing secret values.
- Run as a non-root user where supported. Verify writable paths and mounted volume ownership, CPU and memory ceilings, signal handling and shutdown grace. Check an image built without cache as well as the production target architecture.
- Review the resolved Compose configuration privately. Use an isolated project with disposable volumes. Check explicit external networks, bind mounts and fixed names that may escape project isolation. Bind local-only ports to loopback. Gate dependent startup on meaningful [health checks](https://docs.docker.com/compose/how-tos/startup-order/) and handle reconnects after startup.
- Restart the database during a synthetic request, verify client recovery and confirm persisted test rows after recreation. Test the previous image against the current schema. Remove only resources created for this exercise.
