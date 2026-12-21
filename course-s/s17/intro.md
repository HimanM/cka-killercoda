#### Restore vault/reader using existing PV cka-vault. Replace only the empty, never-bound claim vault/backup with a classless 1Gi RWO claim for that volume. Keep app using busybox:1.36 and files mounted at /data. You may recreate the Pod. Preserve the original record.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
