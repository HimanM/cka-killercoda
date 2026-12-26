Deployment `cache` in namespace `studio` currently has `0` replicas:
- Scale Deployment `cache` to `3` Ready replicas.
- Set the `RollingUpdate` strategy with literal percentage values `maxUnavailable` `25%` and `maxSurge` `50%`.
- Upgrade container `app` to image `nginx:1.28` and preserve Deployment `cache`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
