On `controlplane`, save an `etcd` snapshot as `before.db` under `/var/backups/cka` with a matching checksum sidecar ending in `.sha256`. Keep the API server and `etcd` running.

Use the machines and files in this session. Inspect the current state before making changes.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
