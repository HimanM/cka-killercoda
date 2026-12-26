Create HTTPRoute `shop` in namespace `cka-gw` attached to listener `http` on Gateway `edge` for hostname `app.example.com`, routing requests to Service `web` on port `80`, and confirm `web` responds at `/`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
