Build the static storage stack in namespace `vault`:
- Create StorageClass `cka-manual` (`kubernetes.io/no-provisioner`, `Immediate` binding, `Retain` reclaim policy, `allowVolumeExpansion: true`).
- Create a `1Gi` `ReadWriteOnce` `Retain` PersistentVolume `cka-disk` in StorageClass `cka-manual` using `hostPath` `/var/local/cka-disk` (`DirectoryOrCreate`).
- Create a `512Mi` `ReadWriteOnce` PersistentVolumeClaim `disk` in namespace `vault` using StorageClass `cka-manual`.
- Run Pod `reader` in namespace `vault` scheduled to the hostname in `~/worker.txt`, with container `app` (`busybox:1.36`) mounting claim `disk` as volume `files` at `/data`, and copy `~/value.txt` to `/data/record`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
