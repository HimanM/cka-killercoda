In namespace `drill` of this two-node `kind` cluster (`exam-control-plane` and `exam-worker`), update Service `web` so NodePort `30080` serves traffic through either node while keeping the single backend Pod on `exam-worker`. Verify reachability to the `exam-control-plane` node address saved in `~/node-address` from the host.

Use cluster context `kind-exam` (environment file `~/fault/env`). Preserve Service `web` and NodePort `30080`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
