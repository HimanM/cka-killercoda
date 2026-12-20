## m10 · Timed case 10

### On the public GatewayClass, build shop/edge and an HTTPRoute for store.lab/api. The backend is shop/api on Service port 80. Preserve the URL and demonstrate a successful response.

Use GatewayClass public. Create shop/edge and shop/store with listener http on 80, host store.lab and PathPrefix /api to api:80. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
