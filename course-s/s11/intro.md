#### The classless claim vault/ledger and its reader already exist. Create a 1Gi local filesystem PV named cka-ledger with ReadWriteOnce and Retain using the worker hostname and directory in ~/disk.txt. Restrict it to that worker. Preserve the claim and Pod. Confirm /data/record is readable.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
