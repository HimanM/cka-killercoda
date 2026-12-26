Deployment `analytics` in namespace `mem-lab` has `2` replicas stuck `Pending`. Measured workload memory usage is under `50Mi`.

- Resolve the scheduling failure so both replicas run `Ready`.
- Set container memory requests to at most `256Mi`.
- Preserve `2` replicas and container image `nginx:1.27`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
