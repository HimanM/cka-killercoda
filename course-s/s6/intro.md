In namespace `data`, create a `2`-replica StatefulSet named `ledger` and its headless Service named `ledger`:
- Use `app=ledger` for both selectors and expose port `80` named `http`.
- Run image `nginx:1.27` in container `server`.
- Define `volumeClaimTemplates` named `files` using StorageClass `fast` with `ReadWriteOnce` and `2Gi` per replica, mounted at `/data`.

Only the StatefulSet `ledger` and headless Service `ledger` definitions in namespace `data` are evaluated.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
