In namespace `shop`, ConfigMap `settings` defines `MODE` as `prod`, while Deployment `web` still runs with `dev`. Reconcile Deployment `web` with ConfigMap `settings` without hardcoding `MODE` and verify `prod` inside the running Pod.

Preserve the `envFrom` reference to ConfigMap `settings` on Deployment `web` in namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
