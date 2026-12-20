## m11 · Timed case 11

### Route shop/store targets data/orders. Its attachment succeeds but status reports RefNotPermitted. Authorize HTTPRoutes from shop to reference only that Service in data.

Add a ReferenceGrant in the backend namespace. Authorize only the source namespace’s HTTPRoutes to access the single target Service. Keep route and parent unchanged. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
