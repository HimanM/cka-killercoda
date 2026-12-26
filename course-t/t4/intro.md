On `controlplane`, save a live `etcd` snapshot as `before.db` in `/var/backups/cka` along with a SHA-256 checksum sidecar ending in `.sha256` (`before.db.sha256`). Keep both the API server and `etcd` running.

Inspect the current state on `controlplane` before making changes.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
