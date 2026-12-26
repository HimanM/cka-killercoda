Restore `/var/backups/cka/before.db` into a new data directory (keeping `/var/lib/etcd` intact) using the `controlplane` peer URL, with revision bump and compaction, and recover ConfigMap `invoice` with `batch=may` in namespace `checkout`. After recovery, create ConfigMap `post-check` with `ok=yes` in namespace `checkout`.

Inspect the current `etcd` manifest and state on `controlplane` before making changes.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
