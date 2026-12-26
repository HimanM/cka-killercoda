Prepare the worker node for maintenance without disrupting workload availability.

- Cordon and drain the worker node while keeping DaemonSet Pods intact and allowing `emptyDir` data deletion.
- Ensure both replicas of Deployment `checkout` in namespace `maintenance` are running and `Ready` on `controlplane`.
- Leave the worker node cordoned.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
