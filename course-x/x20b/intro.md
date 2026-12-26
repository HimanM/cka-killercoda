In namespace `shop`, update Deployment `web` container `nginx` to image `nginx:1.28` and add environment variable `MODE=blue`. Trigger a single rollout after reviewing both changes, assuming the Deployment is initially healthy and unpaused.

In namespace `shop`, edit Deployment `web` and ensure the rollout is resumed.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
