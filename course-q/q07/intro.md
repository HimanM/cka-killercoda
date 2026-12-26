**Namespace:** `repair`

Change ConfigMap `mode` key `MODE` to `prod` in namespace `repair`. Inject only that key as `MODE` into container `nginx` of Deployment `web` via `configMapKeyRef`, with no literal values, and verify the new environment.

Keep the original Deployment `web` and client Pods in namespace `repair`. Verify the intended behavior in addition to the object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
