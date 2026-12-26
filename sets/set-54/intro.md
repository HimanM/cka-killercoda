**W3 · Generate, edit and check an HPA**

Create a `HorizontalPodAutoscaler` named `web` in namespace `shop` targeting Deployment `web`:
- Set `minReplicas` to `2` and `maxReplicas` to `6`.
- Target an average CPU utilization of `60%`.
- Set the scale-down `stabilizationWindowSeconds` to `300`.

Deployment `web` in namespace `shop` already defines CPU requests. Live metrics availability depends on whether Metrics Server is installed in the cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
