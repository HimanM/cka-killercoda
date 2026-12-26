Deployment `lost` in namespace `cka-proof` has `3` desired replicas, but no ReplicaSet exists. Diagnose the control-plane failure and restore Deployment `lost` without recreating the workload (backup manifests are in `/root/cka-recovery`).

Inspect the static Pod manifests and running containers on `controlplane` before making changes.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
