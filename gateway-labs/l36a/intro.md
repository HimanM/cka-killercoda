Edit HTTPRoute `shop` in namespace `cka-gw` so only exact path `/health` routes to Service `api` on port `80`, while all other requests fall back to Service `web` on port `80` without rewrites.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
