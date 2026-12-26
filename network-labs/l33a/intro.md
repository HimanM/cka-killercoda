In namespace `cka-gw`, HTTPRoute `shop` fails to attach to Gateway `edge` because its `parentRefs` references a non-existent listener. Repair only the `parentRefs` section of HTTPRoute `shop` so it attaches to listener `http` on Gateway `edge`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
