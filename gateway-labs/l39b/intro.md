In namespace `cka-gw`, create TLS Secret `edge-tls` from `~/tls.crt` and `~/tls.key`, add HTTPS listener `secure` on port `443` for `app.example.com` on Gateway `edge` referencing Secret `edge-tls`, and attach HTTPRoute `shop` while keeping HTTP listener `http` active.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
