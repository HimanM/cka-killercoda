In this two-node `kind` cluster (`exam-control-plane` and `exam-worker`), Pod `local` on `exam-control-plane` cannot reach Pod `remote` on `exam-worker` in namespace `drill` on port `80`. Repair the accidental route inside `exam-control-plane` while leaving Flannel and both original Pods intact.

Use cluster context `kind-exam` (environment file `~/fault/env`). Verify connectivity from Pod `local` in namespace `drill` to the Pod IP of `remote` on port `80`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
