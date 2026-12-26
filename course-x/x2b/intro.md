On `controlplane`, use the original kubeadm files in `/root/cka-recovery` to restore the API server without changing cluster data or the CA. A startup error can leave port `6443` closed.

Use the machines and files in this session. Inspect the current state before making changes.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
