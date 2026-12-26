Worker `node01` stopped reporting a fresh heartbeat. Connect to `node01` via SSH and restore the worker to `Ready` with a renewing `Lease` so Pod `waiting` in namespace `cka-proof` starts running. Keep the existing worker registration and data intact.

Check `renewTime` on `Lease` `node01` in namespace `kube-node-lease` and inspect `kubelet` on `node01`.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
