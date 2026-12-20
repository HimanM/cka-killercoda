## L41a · Two different namespace permissions

### Gateway 15   /   Allow attachment to listener http only from namespaces labeled gateway-access=allowed. The route is in apps.

Set allowedRoutes on edge/http to select gateway-access=allowed. Label the route namespace accordingly. Only explicitly allowed namespaces should attach. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
