Deployment `batch` in namespace `drill` uses PriorityClass `special` (`preemptionPolicy: Never`) and `nodeSelector` `disk=ssd`, yet stays `Pending` because node `exam-worker` has taint `dedicated=batch:NoSchedule`. Add only a precise toleration to Deployment `batch` so it schedules on `exam-worker`.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Keep label `disk=ssd`, taint `dedicated=batch:NoSchedule`, and existing scheduling requirements intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
