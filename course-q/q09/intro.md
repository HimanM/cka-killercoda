**Namespace:** `repair`

In namespace `repair`, create NetworkPolicy `web-in` for `app=web`. Permit ingress only from Pods with `role=client` in the same namespace on TCP port `80`. Use `matchLabels`, leave egress untouched, and test both allowed and denied client Pods.

Keep the original Deployment `web` and client Pods in namespace `repair`. Verify the intended behavior in addition to the object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
