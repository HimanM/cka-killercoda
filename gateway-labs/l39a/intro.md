In namespace `cka-gw`, HTTPRoute `shop` references listener `web`, while Gateway `edge` exposes only listener `http`. Repair only the `parentRefs` section of HTTPRoute `shop` to attach to listener `http` on Gateway `edge` while preserving the backend.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
