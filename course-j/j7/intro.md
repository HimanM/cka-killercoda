In this two-node `kind` cluster (`exam-control-plane` and `exam-worker`), Pod `probe` on `exam-worker` cannot reach Service `site` in namespace `drill` on port `80`. Restore `kube-proxy` placement across the cluster so `probe` can reach Service `site` on port `80`, leaving the `site` application intact.

Use cluster context `kind-exam` (environment file `~/fault/env`). Keep the operating system node selector on `kube-proxy` intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
