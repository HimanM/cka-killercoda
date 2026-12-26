Verify `/var/backups/cka/offline.db` against `/var/backups/cka/offline.sha256` and perform an offline restore into `/var/backups/cka/trial`. Never switch the live cluster to that directory.

Keep `/var/lib/etcd` and the running cluster unchanged.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
