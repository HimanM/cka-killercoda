In namespace `cka-gw`, HTTPRoute `shop` targets Service `web`, but Service `web` selects `app=wrong` and has no healthy backend endpoints. Repair Service `web` in place while keeping HTTPRoute `shop` unchanged, and confirm a working response through the proxy.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
