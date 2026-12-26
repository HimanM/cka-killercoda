In namespace `cka-gw`, HTTPRoute `shop` reports `BackendNotFound` because it references `web-typo`. Repair HTTPRoute `shop` to reference Service `web` on port `80` without creating another Service.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
