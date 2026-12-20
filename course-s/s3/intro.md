## S3 · Recover a retained disk safely

### A former PVC was deleted. The database must reuse PV db-old with its original files. The PV is Released with reclaim policy Retain. No other workload is using the disk.

Use data/db-storage and a 5Gi archive-class RWO claim. Dummy CSI binding only. Never mount.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
