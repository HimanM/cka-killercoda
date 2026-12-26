**Namespace:** `place`

Add an `Equal` toleration to Deployment `batch` in namespace `place` for taint `dedicated=batch:NoSchedule`. Do not create a taint.

Use Deployment Pod templates in namespace `place`. Wait for Pod `cache` to be scheduled before starting. Do not change nodes.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
