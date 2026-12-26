In namespace `cka-gw`, Service `api` publishes port `8081` targeting container port `80`, while HTTPRoute `shop` references the wrong backend port. Repair the backend port on HTTPRoute `shop` to match Service `api` while keeping `targetPort` `80` on Service `api`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
