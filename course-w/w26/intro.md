Container `app` in Deployment `edge` in namespace `studio` requires `12` seconds to initialize:
- Add a `startupProbe` checking HTTP `/health` on port `8080` with `periodSeconds` `4`, `timeoutSeconds` `1`, and `failureThreshold` `10` (allowing `40` seconds for startup).
- Preserve the existing `readinessProbe`, `livenessProbe`, and container command.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
