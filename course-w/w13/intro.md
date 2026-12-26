In namespace `shop`, the existing `HorizontalPodAutoscaler` `web` targets Deployment `web` at `60%` CPU utilization, but reports `unknown` CPU because container `nginx` has no CPU request.
- Set the CPU request for container `nginx` in Deployment `web` to `200m`.

Keep sidecar container `observer` (`50m` CPU request) and `HorizontalPodAutoscaler` `web` unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
