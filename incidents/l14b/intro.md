## L14b · Stale values after a rollout

### Repair 22   /   The ConfigMap contains MODE=prod but the process still prints dev.

Reconcile shop/web with its ConfigMap without hardcoding MODE. Verify prod inside the running Pod.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
