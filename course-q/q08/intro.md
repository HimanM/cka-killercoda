**Namespace:** `repair`

In namespace `repair`, create Role `observe` with one rule for `get` and `list` on core `pods` only. Bind it to ServiceAccount `audit` via RoleBinding `audit-read`, and confirm Pod listing is allowed and Secret reading is denied.

Keep the original Deployment `web` and client Pods in namespace `repair`. Verify the intended behavior in addition to the object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
