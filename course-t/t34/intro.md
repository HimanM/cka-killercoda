#### On controlplane restore the original kubelet configuration and service. Keep the API and etcd containers running. Save /var/backups/cka/direct.db and direct.db.sha256 there. Restore an offline copy into trial there. Capture both output streams of save and restore in ~/save.log and ~/restore.log respectively.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
