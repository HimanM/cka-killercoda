## L33a · The listener and its backend disagree

### Network 16   /   No traffic reaches a route. The parent Gateway exists but the named listener has zero attached routes.

Repair only the parent section of cka-gw/shop to attach to edge/http. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
