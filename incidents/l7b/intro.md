Worker node `node01` is `NotReady` due to a container runtime failure. Connect to `node01` via SSH, restore the runtime service without resetting the node, and confirm `node01` returns to `Ready` with Pod `waiting` in namespace `cka-proof` running.

Keep the existing registration for `node01`, its lease, and ConfigMap `original` in namespace `cka-proof` intact.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
