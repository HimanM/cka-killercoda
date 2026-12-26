On cluster context `kind-exam` (environment file `~/fault/env`), existing Pods continue running, but Pod `waiting` in namespace `drill` remains `Pending` with no node assigned. Restore the missing scheduler from its displaced manifest in `/root` inside `exam-control-plane` without manually assigning the Pod.

This single-node `kind` cluster runs only `exam-control-plane` in context `kind-exam` (environment file `~/fault/env`). Recover scheduling from the displaced manifest in `/root` inside `exam-control-plane` so Pod `waiting` in namespace `drill` schedules normally.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
