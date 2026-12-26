StorageClasses `fast` and `slow` are both marked default. Set `fast` as the sole default StorageClass while preserving StorageClass `slow` and keeping the bound PersistentVolumeClaim `history` in namespace `drill` attached to PersistentVolume `history`.

Use cluster context `kind-exam` (environment file `~/fault/env`) on single node `exam-control-plane`. Do not delete StorageClass `slow` or recreate PersistentVolumeClaim `history`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
