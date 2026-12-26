On `controlplane`, restore the original `kubelet` configuration and service (preserved files are in `~/cka-recovery`) while keeping the API server and `etcd` containers running:
- Save a live `etcd` snapshot to `/var/backups/cka/direct.db` with a SHA-256 checksum sidecar at `/var/backups/cka/direct.db.sha256`.
- Perform an offline restore of `/var/backups/cka/direct.db` into `/var/backups/cka/trial`.
- Capture both stdout and stderr of the snapshot save command in `~/save.log` and of the restore command in `~/restore.log`.

Do not overwrite `/var/lib/etcd` or point the static `etcd` Pod at `/var/backups/cka/trial`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
