Helm release `pilot` in namespace `flight` already has revision `1` (`~/cka-mock/release/agent`, `nginx:1.28`, `2` replicas, selector `app=pilot`) and a failed revision `2` from `~/cka-mock/release/bad`.
- Roll back release `pilot` in namespace `flight` to revision `1`.
- Upgrade `pilot` to image tag `1.29` using `~/cka-mock/release/agent` while preserving the Deployment UID, `app=pilot` selector, and `2` replicas.

Work from `~/cka-mock/release` in namespace `flight`; do not uninstall release `pilot`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
