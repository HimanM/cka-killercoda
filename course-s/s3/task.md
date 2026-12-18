## S3 · Recover a retained disk safely

A former PVC was deleted. The database must reuse PV db-old with its original files. The PV is Released with reclaim policy Retain. No other workload is using the disk.

Use data/db-storage and a 5Gi archive-class RWO claim. Dummy CSI binding only. Never mount.

Select **Check** after solving. For details run `verifyexam S3`. Read the prompt again with `cat ~/S3.txt`. Verify runtime behavior separately.
