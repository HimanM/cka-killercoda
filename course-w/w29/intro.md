#### Fix ~/health.yaml and create studio/health. Preserve app, nginx:1.27 and both periods. Readiness must test for /etc/nginx/nginx.conf with test -f. Liveness must connect to TCP 80. Keep the repaired file.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
