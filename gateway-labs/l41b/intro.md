## L41b · Two different namespace permissions

### Gateway 16   /   That route now needs the Service web in cka-gw. The parent accepts it but backend access is denied.

Add a ReferenceGrant in the backend namespace. Authorize only the source namespace’s HTTPRoutes to access the single target Service. Keep route and parent unchanged. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
