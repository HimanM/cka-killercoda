In namespace `cka-gw`, HTTPRoute `shop` uses port `8080` in `backendRefs` while Service `web` publishes port `80`. Repair HTTPRoute `shop` to reference Service `web` on port `80` while leaving Service `web` intact.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
