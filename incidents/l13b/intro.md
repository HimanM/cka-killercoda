In namespace `shop`, Deployment `init-shop` is stuck in `Init:0/1` because init container `init` polls Service `db` on the wrong port. Update init container `init` to use the actual port exposed by Service `db` so the main container starts and becomes `Ready`.

Inspect Service `db` and the logs of init container `init` in namespace `shop` before updating Deployment `init-shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
