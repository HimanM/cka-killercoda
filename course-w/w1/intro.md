Update the `nginx` container image of Deployment `web` in namespace `shop` to `nginx:1.28`.
- Configure the `RollingUpdate` strategy with `maxUnavailable` `0` and `maxSurge` `1` so at least `2` replicas remain ready during the rollout.

Keep `2` replicas on Deployment `web` in namespace `shop`. Ensure the rollout completes and both replicas are Ready.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
