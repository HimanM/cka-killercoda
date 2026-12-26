Service `web` in namespace `drill` is a `LoadBalancer` Service with NodePort `30080` whose external address stays `Pending` without a cloud load balancer. Preserve the existing `LoadBalancer` Service `web` and save the successful HTTP response from its NodePort address to `~/response`.

Use cluster context `kind-exam` (environment file `~/fault/env`) on single node `exam-control-plane`. Check `~/node-address` for the NodePort URL and keep Service `web` intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
