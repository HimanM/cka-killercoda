GatewayClass `cka-eg` and its Gateway resources in namespace `cka-gw` have no current acceptance because the Envoy Gateway controller Deployment was scaled to `0`. Restore the controller Deployment in namespace `envoy-gateway-system` to `1` replica and verify current-generation status conditions and proxy traffic.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
