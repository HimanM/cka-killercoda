On `controlplane`, save a live `etcd` snapshot as `direct.db` in `/var/backups/cka` with a SHA-256 checksum sidecar ending in `.sha256` (`direct.db.sha256`). Keep both the API server and `etcd` running, and perform an offline restore into `/var/backups/cka/test` or `/var/backups/cka/trial`.

Do not switch the running cluster to the restored test directory.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
