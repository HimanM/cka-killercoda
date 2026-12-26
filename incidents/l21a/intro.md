PersistentVolumeClaim `reports` in namespace `shop` is `Pending` while PersistentVolume `exam-reports` (`Retain` reclaim policy) stays `Released` due to a stale `claimRef`. Rebind PersistentVolume `exam-reports` to PersistentVolumeClaim `reports` while preserving the PV identity and data.

Do not recreate PersistentVolume `exam-reports` or mount any other volume.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
