In namespace `cka-gw`, keep HTTPS routing on HTTPRoute `shop` to Service `web`, and add a separate HTTPRoute `redirect` attached to listener `http` on Gateway `edge` for `app.example.com` that returns a `301` redirect to `https` while preserving the original request path.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
