## L16b · Two independent attachment checks

### Repair 30   /   Attachment is permitted but the route still misses listener secure. The HTTPS listener only serves store.lab.

Repair the hostname of shop/orders so it matches listener secure on edge/edge. Confirm HTTPS using the supplied certificate. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
