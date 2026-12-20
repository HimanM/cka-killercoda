## D5 · Pod affinity for a nearby dependency

### A cache Pod in shop has role=cache. A new client must run on the same physical host as a matching cache. Do not hard-code the host. There may be several cache Pods.

The cache is prepared. Name the client near-cache.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
