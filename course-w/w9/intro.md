Deployment `web` in namespace `shop` runs `3` replicas matching label `app=web`. Create a `PodDisruptionBudget` named `web` in namespace `shop` that ensures at least `2` Pods remain available during voluntary disruptions.

Inspect the `PodDisruptionBudget` status without draining any node.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
