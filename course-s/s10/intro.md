A `1Gi` local PersistentVolume named `cka-cache` already exists.
- Create non-default StorageClass `cka-wait` with provisioner `kubernetes.io/no-provisioner`, `WaitForFirstConsumer` binding, and reclaim policy `Retain`.
- Create a `512Mi` `ReadWriteOnce` PersistentVolumeClaim named `cache` in namespace `vault` using StorageClass `cka-wait`.
- Keep the existing Pod `reader` in namespace `vault` and confirm it can read `/data/record`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
