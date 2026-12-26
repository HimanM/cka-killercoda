**N2 · Fix a Service with no traffic**

In namespace `shop`, Pod `api` carries label `app=api` and listens on port `8080`, while Service `api` has a mismatched selector and `targetPort`.
- Repair Service `api` so it selects `app=api` and sets `targetPort` to `8080` on Service port `80`.
- Preserve Service `api` and its existing `clusterIP`.

Backend Pod `api` exposes `/health`. Verify Service connectivity from Pod `client` in namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
