Node `exam-control-plane` is `NotReady` after bootstrap because no CNI plugin is installed. Install the supplied manifest `~/fault/flannel.yaml` and confirm node readiness, Pod networking, and DNS lookups from Pod `probe` in namespace `drill`.

Use cluster context `kind-exam` (environment file `~/fault/env`) on single node `exam-control-plane`. Do not rebuild the cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
