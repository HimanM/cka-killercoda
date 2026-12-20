## P21 · Rollback creates another revision

### Continue P20. The task explicitly asks for a rollback to the first release, followed by a corrected upgrade to nginx:1.29. Preserve the release, two replicas and original selector. Do not uninstall it.

Start with the failed upgrade already recorded. Use ~/cka-mock/release. Roll back pilot to 1 in flight, upgrade with agent and retain the Deployment UID, selector and two replicas.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
