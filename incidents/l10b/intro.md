In namespace `shop`, PersistentVolumeClaim `reports` is `Bound`, but Pod `reports` is stuck in `ContainerCreating` due to a missing ConfigMap volume source. Restore the missing ConfigMap so Pod `reports` reads `prod` from `/config/mode` and becomes `Ready`.

Keep the bound PersistentVolumeClaim `reports` and its mount at `/reports` unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
