## L9b · The API points at the wrong database

### Native two-node lab. Use controlplane and the original kubeadm files in /root/cka-recovery. Restore the API without changing the data or CA. This is a fresh incident. A startup error can leave port 6443 closed.

Use the machines and files in this session. Inspect the current state before making changes.

---

**Native two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
