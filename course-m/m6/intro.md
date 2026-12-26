Deployment `web` in namespace `shop` has `2` replicas and no CPU requests. Set `200m` CPU request per `nginx` container, configure scaling from `2` to `6` replicas at `60%` average CPU utilization, and set a `300`-second scale-down stabilization window.

Name the HorizontalPodAutoscaler `web` in namespace `shop`. Wait for both `web` replicas, check runtime CPU metrics separately, and leave the metrics system unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
