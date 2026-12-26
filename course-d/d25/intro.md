Deployment `wordpress` in namespace `sizing` runs `3` replicas on a worker node without resource requests or limits.

- Scale Deployment `wordpress` in namespace `sizing` to `0`.
- Inspect the target worker node's allocatable CPU and memory, reserving approximately `15%` to `20%` for node and system overhead.
- Configure identical CPU and memory `requests` and `limits` evenly across `3` Pods on both init container `fetch-assets` and main container `web`.
- Scale Deployment `wordpress` back to `3` `Ready` replicas.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
