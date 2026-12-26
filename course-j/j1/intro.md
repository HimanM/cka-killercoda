Client Pod `probe` in namespace `tools` cannot reach Service `web` in namespace `shop` on port `80`. Repair Service `web` while preserving port `80`, and verify connectivity from `probe`.

Do not modify the backend Pod in namespace `shop` or Pod `probe` in namespace `tools`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
