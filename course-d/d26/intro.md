- Taint the Ready worker node with `workload=gpu:NoSchedule`.
- Create Pod `gpu-worker` in namespace `dedicated` with container `gpu-worker` using image `nginx:1.27`.
- Add an `Equal` toleration for `workload=gpu:NoSchedule` and a `nodeSelector` matching the worker node's `kubernetes.io/hostname` label.
- Verify that Pod `gpu-worker` runs `Ready` on that worker node.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
