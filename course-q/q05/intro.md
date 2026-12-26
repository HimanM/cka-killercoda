**Namespace:** `place`

Add a `kubernetes.io/hostname` topology spread constraint to Deployment `front` in namespace `place` with `maxSkew` `1`, `ScheduleAnyway`, and `matchLabels` `app=front`. Preserve the earlier anti-affinity when running the full set.

Use Deployment Pod templates in namespace `place`. Wait for Pod `cache` to be scheduled before starting. Do not change nodes.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
