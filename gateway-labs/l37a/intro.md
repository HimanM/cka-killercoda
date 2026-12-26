Edit HTTPRoute `shop` in namespace `cka-gw` to split traffic between Service `web` and Service `canary` (both on port `80`) at an `80` to `20` ratio using backend weights, without changing replica counts.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
