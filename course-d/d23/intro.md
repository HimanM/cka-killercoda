Deployment `index` in namespace `studio` must run on the worker node. Update its existing required `kubernetes.io/hostname` node affinity rule in place with a single `In` expression matching the current worker's `kubernetes.io/hostname` label.
- Do not modify node labels, remove the hard rule, or set `nodeName`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
