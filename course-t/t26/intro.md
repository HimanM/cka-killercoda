Restore `/var/backups/cka/before.db` into a new data directory (keeping `/var/lib/etcd` intact) using the `controlplane` peer URL, with revision bump and compaction. Recover the original ConfigMap `invoice` with `batch=may` in namespace `checkout` and verify its UID matches `/root/cka-recovery/invoice.uid`.

Inspect the current `etcd` manifest and state on `controlplane` before making changes.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
