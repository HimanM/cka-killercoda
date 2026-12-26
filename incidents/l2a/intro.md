Deployment `batch` in namespace `drill` is `Pending` because node `exam-worker` has label `disk=ssd` and taint `dedicated=batch:NoSchedule`. Add only a precise toleration to Deployment `batch` so it schedules on `exam-worker` while keeping the existing `nodeSelector` and node taint intact.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Keep label `disk=ssd` and taint `dedicated=batch:NoSchedule` unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
