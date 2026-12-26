**Namespace:** `repair`

In namespace `repair`, set CPU request `100m` and memory limit `128Mi` on container `nginx` of Deployment `web`. Retain the previous `MODE` reference when running the full set, and verify the rollout.

Keep the original Deployment `web` and client Pods in namespace `repair`. Verify the intended behavior in addition to the object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
