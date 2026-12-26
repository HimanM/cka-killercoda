The Envoy proxy Service in namespace `envoy-gateway-system` has no external address while local port forwarding works. Forward traffic to the proxy Service with `Host` header `app.example.com` and save the successful body from `/` to `~/response`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port; the local proxy Service may remain `Pending` externally.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
