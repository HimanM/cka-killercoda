In namespace `cka-gw`, create HTTPRoute `shop` attached to listener `http` on Gateway `edge` to migrate path `/app` for hostname `app.example.com` to Service `web` on port `80`, keeping Ingress `old` intact.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
