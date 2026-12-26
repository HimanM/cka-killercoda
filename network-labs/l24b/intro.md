Pod `waiting` in namespace `drill` fails sandbox creation on `exam-worker` with a missing CNI plugin error. Inspect `/root` inside `exam-worker` for the misplaced plugin, restore `/opt/cni/bin`, and recover Pod `waiting` without deleting the cluster.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Confirm Pod `waiting` reaches `Ready` and resolves cluster DNS.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
