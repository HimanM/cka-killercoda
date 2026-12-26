In namespace `envoy-gateway-system`, the Envoy proxy Service for Gateway `edge` in namespace `cka-gw` has no external IP. Forward traffic locally to the proxy Service with `Host` header `app.example.com` without installing a load balancer and save the body from `/` to `~/response`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port; the local proxy Service may remain `Pending` externally.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
