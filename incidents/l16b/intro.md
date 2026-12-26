HTTPRoute `orders` in namespace `shop` targets listener `secure` on Gateway `edge` in namespace `edge`, but its hostname does not match `store.lab`. Update the hostname on HTTPRoute `orders` to `store.lab` and confirm HTTPS traffic using the supplied certificate.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
