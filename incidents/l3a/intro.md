In namespace `shop`, container `app` in Deployment `checkout` restarted after a command edit. Save its previous container log to `~/previous.log`, then repair Deployment `checkout` so both containers (`app` and `sidecar`) become `Ready` while keeping their names and images (`busybox:1.36`).

Capture the previous log into `~/previous.log` before replacing the failing Pod.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
