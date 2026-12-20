## T23 · Take a snapshot with explicit flags

### Native two-node lab. Work on controlplane. Save direct.db under /var/backups/cka with a sha256sum sidecar ending in .sha256. Keep the API and etcd running. Restore an offline copy into test or trial there.

Use the machines and files in this session. Inspect the current state before making changes.

---

**Native two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
