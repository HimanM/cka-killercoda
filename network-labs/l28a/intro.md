Pod `probe` in namespace `drill` on `exam-worker` cannot reach Service `site` in namespace `drill` on port `80`. Restore `kube-proxy` placement across both nodes while leaving the application intact.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Prove Pod `probe` reaches Service `site` on port `80`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
