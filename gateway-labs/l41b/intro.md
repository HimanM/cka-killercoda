HTTPRoute `shop` in namespace `apps` attaches to Gateway `edge` in namespace `cka-gw`, but backend access to Service `web` in namespace `cka-gw` is denied. Create a `ReferenceGrant` in namespace `cka-gw` authorizing only `HTTPRoute` resources from namespace `apps` to access Service `web`, keeping route and Gateway unchanged.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
