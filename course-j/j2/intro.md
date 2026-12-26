In this two-node `kind` cluster (`exam-control-plane` and `exam-worker`), Pod `waiting` in namespace `drill` fails sandbox creation on `exam-worker`. Restore the missing CNI plugin on `exam-worker` (check `/root` inside `exam-worker`) so `waiting` starts and resolves DNS without replacing the cluster.

Use cluster context `kind-exam` (environment file `~/fault/env`). Access node containers (`exam-control-plane` or `exam-worker`) via Docker without modifying the cluster configuration.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
