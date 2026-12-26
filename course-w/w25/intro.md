Stabilize Deployment `edge` in namespace `studio`:
- Update the `livenessProbe` on container `app` to check TCP port `8080` every `9` seconds with a `2` second timeout and `failureThreshold` of `4`.
- Preserve the existing `readinessProbe`, container image, and command.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
