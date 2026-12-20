#### A writer has finished and its Pod has been removed. Keep the original vault/exports PVC and its PV. Create vault/reader with container app using busybox:1.36. Mount the claim read-only as files at /data. Keep the Pod running and save the unchanged /data/receipt line in ~/receipt.txt.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
