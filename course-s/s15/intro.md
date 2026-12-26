Expand PersistentVolumeClaim `data` in namespace `vault` from `32Mi` to `64Mi` while preserving the original PVC, bound PersistentVolume, and running Pod `reader`.
- Wait for both the PVC and PV to report the new capacity, then save the original `/data/record` from the mounted volume to `~/record.txt`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
