Restore Service traffic to Deployment `edge` in namespace `studio`:
- Container `app` serves HTTP `/health` on port `8080`.
- Update its `readinessProbe` to check HTTP `/health` on port `8080` every `7` seconds with a `2` second timeout and `failureThreshold` of `3`.
- Preserve the container image, command, and existing Service.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
