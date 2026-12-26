Service `web` in namespace `drill` exposes NodePort `30080` with `externalTrafficPolicy` set to `Local`, causing external NodePort requests on `exam-control-plane` to fail when the backend runs on `exam-worker`. Update Service `web` so NodePort `30080` serves through either node while keeping a backend on `exam-worker`.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Test the `exam-control-plane` NodePort URL in `~/node-address` from the host.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
