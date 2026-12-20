## W6 · Combine placement and admission rules

### Run a Pod only on nodes labelled disk=ssd and tolerate dedicated=batch:NoSchedule. The namespace requires explicit CPU and memory requests and limits.

Create Pod shop/batch. Use container worker with nginx:1.27, requests of 100m and 64Mi, limits of 500m and 256Mi. Use required node affinity. Pending is acceptable.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
