## D7 · Soft anti-affinity and rollout stalls

### A frontend has two replicas and a single eligible worker. Spread replicas when possible, but keep both running when the second worker is unavailable. Preserve the original image and Deployment selector.

Namespace shop. Edit Deployment front. Replace its hard rule with a preferred one on app=front using hostname.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
