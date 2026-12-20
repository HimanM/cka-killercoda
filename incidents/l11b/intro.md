## L11b · Access denied and kubelet identity

### Native two-node lab. Worker w2 is node01. Use ssh node01. Restore the original worker, a renewing lease and cka-proof/waiting. The broken rotation is modeled by a displaced client symlink in /root. Its target is still valid.

Use the machines and files in this session. Inspect the current state before making changes.

---

**Native two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
