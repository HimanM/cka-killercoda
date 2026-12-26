Edit HTTPRoute `shop` in namespace `cka-gw` so requests with header `X-Version` set to `beta` route to Service `canary` on port `80`, keeping Service `web` on port `80` as fallback.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
