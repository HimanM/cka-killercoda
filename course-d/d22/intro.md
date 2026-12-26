Extend DaemonSet `agent` in namespace `studio` to run on both nodes without modifying its selector or the control-plane taint.
- Add an `Exists` toleration for `node-role.kubernetes.io/control-plane` with effect `NoSchedule` to the existing DaemonSet.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
