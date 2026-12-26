Both `exam-control-plane` and `exam-worker` have label `pool=monitor`, but DaemonSet `agent` in namespace `drill` schedules on only one node. Update DaemonSet `agent` so it covers both nodes without modifying either node or removing its `nodeSelector`.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Retain the `pool=monitor` selector on DaemonSet `agent`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
