**Namespace:** `place`

Give Deployment `front` in namespace `place` a preferred Pod anti-affinity term of weight `100` against `app=front` in its own namespace using `kubernetes.io/hostname` topology. Retain `2` replicas and allow them to share one worker node.

Use Deployment Pod templates in namespace `place`. Wait for Pod `cache` to be scheduled before starting. Do not change nodes.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
