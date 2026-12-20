## T27 · Only the stopped member’s database survives

### Native two-node lab. Use the offline training copy /var/backups/cka/offline.db. Verify offline.sha256 and recover into trial there. Never switch the live cluster.

Use the machines and files in this session. Inspect the current state before making changes.

---

**Native two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
