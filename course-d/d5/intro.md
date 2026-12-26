A Pod labeled `role=cache` runs in namespace `shop`. Create Pod `near-cache` in namespace `shop` using required Pod affinity (`kubernetes.io/hostname`) so it runs on the same host as a matching `role=cache` Pod without hard-coding a node name.

Pod `cache` in namespace `shop` is already prepared; name the new Pod `near-cache`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
