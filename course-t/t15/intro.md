Worker `node01` stopped reporting as `Ready`. Connect to `node01` via SSH and restore the worker to `Ready` with a renewing `Lease` so Pod `waiting` in namespace `cka-proof` starts running (a displaced client certificate symlink is under `/root` on `node01`, and its target remains valid). Keep the existing worker registration and data intact.

Inspect the `kubelet` logs and PKI files under `/var/lib/kubelet/pki` and `/root` on `node01` before making changes.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
