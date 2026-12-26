**q1 · Placement**

**Namespace:** `place`

Find the node running Pod `cache` in namespace `place` and read its `kubernetes.io/hostname` label. Add a `nodeSelector` for that hostname to Deployment `index` in namespace `place`. Do not set `nodeName` or edit nodes.

Use Deployment Pod templates in namespace `place`. Wait for Pod `cache` to be scheduled before starting. Do not change nodes.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
