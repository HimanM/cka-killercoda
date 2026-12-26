Restore `/var/backups/cka/before.db` into a new data directory (keeping `/var/lib/etcd` intact) using the `controlplane` peer URL, with revision bump and compaction, and recover ConfigMap `release` with `color=blue` in namespace `shop`.

Update the static `etcd` Pod manifest so it mounts the new host data directory at `/var/lib/etcd` inside the container.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
