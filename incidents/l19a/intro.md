In namespace `shop`, PodDisruptionBudget `web` (`minAvailable: 2`) protects `app=web` across Deployments `primary` (`2` replicas) and `spare` (`1` replica), but Deployment `spare` cannot schedule so no disruptions are allowed. Recover Deployment `spare` so all `3` replicas are `Ready` and a disruption becomes possible.

Keep the `3` total replicas across Deployments `primary` and `spare` and preserve PodDisruptionBudget `web`. Do not drain the node.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
