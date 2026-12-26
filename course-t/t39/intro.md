Deployment `db` in namespace `db-lab` cannot start because PersistentVolumeClaim `db-data` stays `Pending`.

- Repair PersistentVolumeClaim `db-data` so it binds using the cluster default StorageClass.
- Verify Deployment `db` reaches `1` `Ready` replica without replacing the Deployment.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
