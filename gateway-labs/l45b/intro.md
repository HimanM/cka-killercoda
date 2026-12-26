HTTPRoute `shop` in namespace `cka-gw` reports a stale `observedGeneration` in its `Accepted` condition after an update because the Envoy Gateway controller was scaled down. Restore the controller Deployment to `1` replica and verify current-generation conditions and traffic on HTTPRoute `shop`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
