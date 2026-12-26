Update HTTPRoute `shop` in namespace `cka-gw` to match prefix `/app` and rewrite the path prefix to `/` on Service `web` (port `80`) without issuing a redirect.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
