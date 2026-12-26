HTTPRoute `store` in namespace `shop` targets Service `orders` in namespace `data`. Attachment succeeds, but status reports `RefNotPermitted`. Authorize HTTPRoutes from namespace `shop` to reference only Service `orders` in namespace `data`.

Envoy Gateway is installed. Add a ReferenceGrant in the backend namespace authorizing only the source namespace's HTTPRoutes to access the single target Service, keeping the route and parent unchanged. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
