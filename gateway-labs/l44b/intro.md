Gateway resources appear in discovery, yet GatewayClass `cka-eg` remains `Pending` and no proxy Service is created. Locate the stalled Envoy Gateway controller Deployment, restore it to `1` replica, and verify current-generation conditions and traffic on HTTPRoute `shop` in namespace `cka-gw`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
