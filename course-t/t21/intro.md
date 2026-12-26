An earlier `etcd` snapshot is already restored in `/var/lib/etcd-may`. Switch the static `etcd` Pod to use `/var/lib/etcd-may` (keeping `/var/lib/etcd` intact) and recover ConfigMap `invoice` with `batch=may` in namespace `checkout`.

Keep both `/var/lib/etcd` and `/var/lib/etcd-may` on disk, and update only the `hostPath` in the static `etcd` manifest.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
