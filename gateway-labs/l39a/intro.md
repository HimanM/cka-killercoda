## L39a · Repair the parent and terminate TLS

### Gateway 11   /   The route names listener web but Gateway edge exposes only http. Preserve the backend.

Repair only the parent section of cka-gw/shop to attach to edge/http. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
