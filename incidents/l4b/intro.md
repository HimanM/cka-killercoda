Service `catalog` in namespace `shop` has endpoint addresses, but requests to Service port `80` fail while direct requests to Pod `catalog` on port `8080` succeed. Repair the existing Service `catalog` without recreating it, preserving Service port `80`.

Keep the original Service `catalog` UID and port `80` in namespace `shop`, and verify connectivity from Pod `probe` in namespace `tools`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
