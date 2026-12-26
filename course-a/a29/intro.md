ServiceAccount `reader` exists in namespace `ui`. Grant it permission in namespace `shop` to `list` Pods and read Pod logs (`pods/log`). Do not grant `get` on Pods, access to Secrets, or any permissions in namespace `data` or other namespaces. Assume no prior grants exist.

Bind the permissions only within namespace `shop` for ServiceAccount `reader` in namespace `ui`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
