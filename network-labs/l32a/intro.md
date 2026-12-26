From Pod `probe` in namespace `drill`, name resolution for `kubernetes.default.svc.cluster.local` fails while direct access to the API server address works. Investigate the cluster DNS workload and configuration in namespace `kube-system`, restore name resolution without replacing the cluster, and verify a fresh lookup from Pod `probe`.

Use cluster context `kind-exam` (environment file `~/fault/env`) on single node `exam-control-plane`. Keep Pod `probe` in namespace `drill` intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
