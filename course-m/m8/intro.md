Rebind `Released` PersistentVolume `db-old` to PersistentVolumeClaim `db-storage` in namespace `data`. The old claim is gone; the `5Gi` `archive`-class volume uses `Retain` and `ReadWriteOnce`. Preserve the disk and its files.

Only the binding is graded. Wait for `Released`, and never mount `db-old` because the `example.invalid` CSI driver is fictional.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
