Create ServiceAccount `reviewer` in namespace `studio`. In namespace `review`, create Role `catalog` and RoleBinding `catalog` granting `reviewer` only `get` and `list` on `pods` and `services` in `review`. Ensure `reviewer` has no Pod or Service access in `studio` and no access to Secrets.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
