**Namespace:** `place`

Give Deployment `near` in namespace `place` required Pod affinity for `role=cache` in its own namespace using `matchLabels` and `kubernetes.io/hostname` topology. Do not hard-code a node.

Use Deployment Pod templates in namespace `place`. Wait for Pod `cache` to be scheduled before starting. Do not change nodes.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
