In namespace `shop`, container `app` of Deployment `checkout` restarts after a command edit. Capture its previous terminated log to `~/previous.log` before replacing the Pod, then repair Deployment `checkout` so both containers become `Ready`.

Keep both container names and images intact in Deployment `checkout`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
