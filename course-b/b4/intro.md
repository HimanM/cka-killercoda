On cluster context `kind-exam` (environment file `~/fault/env`), the API server exits after a manifest edit on `exam-control-plane`. Recover API readiness while preserving the original etcd data and PKI; a known-good copy of the manifest is at `/root/api.original` inside `exam-control-plane`.

This single-node `kind` cluster runs only `exam-control-plane` in context `kind-exam` (environment file `~/fault/env`). Inspect the static Pod manifest and local etcd listener inside `exam-control-plane`, and keep the existing data and cluster identity.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
