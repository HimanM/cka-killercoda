## L38a · Migrate one path without losing the host

### Gateway 09   /   Migrate /app from an existing Ingress to edge. Preserve the old route while proving the replacement.

Create cka-gw/shop for /app on edge/http. Keep the old Ingress as migration input. Only Gateway traffic is graded. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
