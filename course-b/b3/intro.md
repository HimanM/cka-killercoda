From Pod `probe` in namespace `drill`, restore name resolution for `kubernetes.default.svc.cluster.local` on cluster context `kind-exam` (environment file `~/fault/env`). Keep Pod `probe` and the existing DNS Service intact, and investigate the failure before editing.

This single-node `kind` cluster runs only `exam-control-plane` in context `kind-exam` (environment file `~/fault/env`). Restore the original lookup path and verify the result from Pod `probe` in namespace `drill`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
