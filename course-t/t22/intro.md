## T22 · Prove a full Kubernetes restore

### Native two-node lab. Restore /var/backups/cka/before.db into a new directory with revision bump and compaction. Use the real controlplane peer URL. Keep /var/lib/etcd. Recover the original checkout/invoice with batch=may. Create post-check in checkout with ok=yes after recovery.

Use the machines and files in this session. Inspect the current state before making changes.

---

**Native two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
