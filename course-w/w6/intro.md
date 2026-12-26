Create Pod `batch` in namespace `shop` with container `worker` using image `nginx:1.27`:
- Configure required node affinity (`requiredDuringSchedulingIgnoredDuringExecution`) matching label `disk=ssd`.
- Add a toleration for taint `dedicated=batch:NoSchedule`.
- Set resource requests to `100m` CPU and `64Mi` memory, and limits to `500m` CPU and `256Mi` memory.

Pod `batch` in namespace `shop` may remain `Pending` if no node matches the scheduling constraints.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
