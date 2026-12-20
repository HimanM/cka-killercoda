## X20b · Stop a bad rollout and pause a good one

### B   Update the nginx image to 1.28 and add MODE=blue. Trigger a single rollout after reviewing both changes. Assume the Deployment is initially healthy and unpaused.

Namespace shop. Edit Deployment web and resume the rollout.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
