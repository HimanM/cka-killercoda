Create Pod `scanner` in namespace `shop` scheduled only onto nodes carrying labels `disk=ssd` and `tier=compute`. Do not set `nodeName` or modify node labels.

Use both labels in `nodeSelector`; `Pending` is acceptable if no node qualifies.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
