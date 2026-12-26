Pod `local` in namespace `drill` on `exam-control-plane` times out when connecting to Pod `remote` in namespace `drill` on `exam-worker` on port `80`. Inside `exam-control-plane`, remove the accidental route to Pod `remote` while leaving Flannel and both Pods intact.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Test connectivity from Pod `local` to the IP of Pod `remote` on port `80`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
