Generate a `HorizontalPodAutoscaler` manifest for Deployment `web` in namespace `shop` and save it to `~/final.yaml` without applying it to the cluster:
- Set `minReplicas` to `2` and `maxReplicas` to `8`.
- Configure two metrics: CPU with an `AverageValue` of `250m` per Pod, and memory with an `Utilization` of `70%`.
- Set the scale-down `stabilizationWindowSeconds` to `300`.

Save the manifest to `~/final.yaml`. Do not create the `HorizontalPodAutoscaler` in the cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
