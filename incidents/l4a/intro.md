Service `catalog` in namespace `shop` has no endpoint addresses even though Pod `catalog` is `Ready`. Repair the existing Service `catalog` without recreating it, preserving port `80`, so Pod `probe` in namespace `tools` can reach it.

Keep the original Service `catalog` UID and port `80` in namespace `shop`, and verify connectivity from Pod `probe` in namespace `tools`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
