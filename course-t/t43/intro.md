Deployment `orders` (`2` replicas) in namespace `cka-proof` has no ReplicaSet and no Pods, and new Pods across the cluster stay unscheduled.

- Diagnose the control-plane components on `controlplane` and repair their configuration (reference copies are under `/root/cka-recovery`).
- Verify Deployment `orders` reaches `2` `Ready` replicas.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
