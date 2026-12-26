From Pod `probe` in namespace `drill`, name resolution for `kubernetes.default.svc.cluster.local` fails while direct access to the API server address works. Restore cluster DNS resolution while keeping Pod `probe` and the existing `kube-dns` Service intact.

Use cluster context `kind-exam` (environment file `~/fault/env`) on single node `exam-control-plane`. Investigate the cluster DNS Service and its backing endpoints before making changes, and verify lookups from Pod `probe`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
