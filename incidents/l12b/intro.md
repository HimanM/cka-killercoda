Update `~/queue.yaml` for Deployment `queue` in namespace `shop` to use an `External` metric named `queue_depth` and pass server dry-run validation. Set `minReplicas` to `1` since `HPAScaleToZero` is not enabled on this cluster.

No external metrics adapter is installed; validate `~/queue.yaml` with server dry-run.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
