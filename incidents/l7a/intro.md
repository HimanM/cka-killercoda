Worker node `node01` is `NotReady`. Connect to `node01` via SSH, diagnose why the node stopped reporting, and restore `node01` to `Ready` without resetting it so its lease renews and Pod `waiting` in namespace `cka-proof` becomes `Ready`.

Keep the existing registration for `node01`, cluster data, and ConfigMap `original` in namespace `cka-proof` intact.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
