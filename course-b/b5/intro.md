On cluster context `kind-exam` (environment file `~/fault/env`), cluster Pod networking is working, but a newly exposed Service `site` in namespace `drill` cannot be reached on port `80`. Identify the missing Service-forwarding component on `exam-control-plane` and restore it without modifying the application.

This single-node `kind` cluster runs only `exam-control-plane` in context `kind-exam` (environment file `~/fault/env`). Restore `kube-proxy` placement on `exam-control-plane` and prove Pod `probe` in namespace `drill` can reach Service `site` on port `80` while leaving the application intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
