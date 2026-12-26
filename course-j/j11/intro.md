From Pod `probe` in namespace `drill` on this single-node `kind` cluster (`exam-control-plane`), restore name resolution for `kubernetes.default.svc.cluster.local` without replacing the cluster. Keep Pod `probe` and all existing Services intact.

Use cluster context `kind-exam` (environment file `~/fault/env`). Inspect the cluster DNS configuration and deployment before making changes, and verify a fresh lookup from Pod `probe` in namespace `drill`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
