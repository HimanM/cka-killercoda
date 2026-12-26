HTTPRoute `shop` in namespace `cka-gw` still responds, while newly created HTTPRoute `new` receives no status because the Envoy Gateway controller was scaled down. Restore the controller Deployment to `1` replica and verify current-generation conditions on both routes and traffic on `shop`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
