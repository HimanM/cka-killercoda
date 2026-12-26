In namespace `shop`, ServiceAccount `audit` can get Pods but receives `Forbidden` when reading Pod logs. Repair Role `audit` to permit `get` on `pods/log` while keeping Pod read access and denying access to `secrets`.

Keep the existing ServiceAccount `audit` and RoleBinding `audit` in namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
