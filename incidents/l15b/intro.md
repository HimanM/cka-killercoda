Gateway `edge` in namespace `cka-gw` serves a mismatched TLS certificate on listener `secure` for host `store.lab`. Update listener `secure` to reference the supplied Secret `shop-tls` while preserving listener `primary` for `app.example.com`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
