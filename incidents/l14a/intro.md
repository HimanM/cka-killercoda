## L14a · Stale values after a rollout

### Repair 21   /   A worker was terminated after its memory limit dropped. Decide whether the event was a container OOM or node eviction.

In shop diagnose Deployment worker. Give it a 64Mi memory limit and keep the command, image and memory request unchanged. Verify a healthy replacement.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
