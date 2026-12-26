Classless PersistentVolumeClaim `ledger` and Pod `reader` already exist in namespace `vault`.
- Create a `1Gi` local filesystem PersistentVolume named `cka-ledger` with `ReadWriteOnce` and `Retain` using the worker hostname and directory in `~/disk.txt`, with `nodeAffinity` restricting it to that worker.
- Preserve PersistentVolumeClaim `ledger` and Pod `reader`, and confirm `/data/record` is readable.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
