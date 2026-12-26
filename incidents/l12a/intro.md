In namespace `shop`, HorizontalPodAutoscaler `web` cannot compute CPU utilization because sidecar container `proxy` in Deployment `web` has no CPU request. Set a `50m` CPU request on container `proxy` while preserving container `app` (`100m`) and HorizontalPodAutoscaler `web`.

This lab verifies container resource requests directly, even on hosts without Metrics Server.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
