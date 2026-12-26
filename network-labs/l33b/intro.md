HTTPRoute `orders` in namespace `shop` attaches to Gateway `edge` in namespace `cka-gw`, but backend access to Service `orders` in namespace `data` is denied. Add a `ReferenceGrant` in namespace `data` authorizing only `HTTPRoute` resources from namespace `shop` to access Service `orders`, keeping route and Gateway unchanged.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
