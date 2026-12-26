Helm release `scout` in namespace `tools` failed an upgrade with a nonexistent image tag. Roll back `scout` in namespace `tools` to revision `3` via Helm rollback.
- Preserve both Deployment UIDs and leave release `scout` in namespace `dev` untouched.

Helm history and the live Deployment template in namespace `tools` are evaluated; inspect Pod readiness separately.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
