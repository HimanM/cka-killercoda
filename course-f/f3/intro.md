In namespace `shop`, clients cannot reach Deployment `web` through Service `front`. Repair Service `front` in place so it routes TCP port `80` to container port `80` on the `web` Pods without replacing the Service.

Deployment `web` and Pod `probe` are already running in namespace `shop`; keep both intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
