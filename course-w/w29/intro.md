Repair `~/health.yaml` and create Pod `health` in namespace `studio`:
- Preserve container `app`, image `nginx:1.27`, and both existing `periodSeconds` settings.
- Configure `readinessProbe` (`exec`) to check `/etc/nginx/nginx.conf` using command `test`, `-f`, `/etc/nginx/nginx.conf`.
- Configure `livenessProbe` (`tcpSocket`) on port `80`.
- Leave the corrected `~/health.yaml` file in place.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
