In namespace `shop`, PersistentVolumeClaim `reports` uses a `WaitForFirstConsumer` StorageClass and remains `Pending` because Pod `reports` sets `nodeName` directly. Replace Pod `reports` using `~/reports.yaml` as a starting point with a `nodeSelector` for the worker hostname (`kubernetes.io/hostname`) instead of `nodeName`.

Keep PersistentVolumeClaim `reports`, its StorageClass, and the volume mount at `/reports` unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
