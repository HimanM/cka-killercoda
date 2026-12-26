PersistentVolume `db-old` is `Released` with reclaim policy `Retain` after its former claim was deleted, and no other workload is using the disk.
- Reclaim and bind `db-old` to a `5Gi` `ReadWriteOnce` PersistentVolumeClaim named `db-storage` in namespace `data` using StorageClass `archive` so its original files are preserved.

Create PersistentVolumeClaim `db-storage` in namespace `data` and verify it binds to `db-old`; do not mount the volume.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
