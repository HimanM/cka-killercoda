On GatewayClass `public`, build Gateway `edge` and an HTTPRoute in namespace `shop` for `store.lab` path `/api` targeting Service `api` in namespace `shop` on port `80`. Preserve the URL path and demonstrate a successful response.

Envoy Gateway is installed. Use GatewayClass `public` to create Gateway `edge` and HTTPRoute `store` in namespace `shop` with listener `http` on port `80`, hostname `store.lab`, and `PathPrefix` `/api` to Service `api` on port `80`. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
