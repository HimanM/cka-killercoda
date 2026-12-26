Deployment `probe-client` in namespace `tools` fails to reach Service `api` in namespace `shop` because its `HEALTH_URL` uses an unqualified name. Update `HEALTH_URL` on Deployment `probe-client` to `http://api.shop/` and confirm its logs report `ok`.

Keep all clients and backends in their existing namespaces (`tools` and `shop`).

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
