Worker node `node01` is `NotReady`. Connect to `node01` via SSH and repair the broken kubelet client certificate symlink (displaced under `/root` with its target still valid) so `node01` returns to `Ready`, its lease renews, and Pod `waiting` in namespace `cka-proof` runs.

Keep the existing registration for `node01`, certificates, and ConfigMap `original` in namespace `cka-proof` intact.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
