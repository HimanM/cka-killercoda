#### Extend DaemonSet studio/agent to both nodes. Keep the control-plane taint and existing selector. Add an explicit Exists toleration for node-role.kubernetes.io/control-plane with effect NoSchedule. Keep the existing DaemonSet.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
