HTTPRoute `shop` in namespace `apps` cannot attach to listener `http` on Gateway `edge` in namespace `cka-gw`. Configure `allowedRoutes` on listener `http` of Gateway `edge` to select namespaces labeled `gateway-access=allowed`, and label namespace `apps` accordingly.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation. Only explicitly labeled namespaces should attach.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
