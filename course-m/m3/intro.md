Grant user `mira` `get` and `list` on Pods and `get` on Pod logs in namespace `shop`. Verify both log and list access, and confirm that deleting Pods, reading Secrets, and listing Pods in namespace `data` remain denied.

Grant permissions to `mira` only in namespace `shop`. Namespaces `shop` and `data` are ready, and `mira` has no existing grants.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
