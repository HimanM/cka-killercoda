Compare `before.db` and `second.db` in `/var/backups/cka` against `/var/backups/cka/trusted.sha256`. Copy only the verified snapshot to `/var/backups/cka/selected.db`.

Do not modify the running cluster or `/var/lib/etcd`.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
