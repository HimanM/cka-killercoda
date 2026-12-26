`kubectl` fails to reach port `6443` on `controlplane`. Diagnose and restore the API server without modifying `etcd` data or the CA (reference manifests are in `/root/cka-recovery`).

Inspect the current state on `controlplane` before making changes.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
