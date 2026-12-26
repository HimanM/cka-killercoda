ServiceAccount `operator` in namespace `cka-proof` can currently `get` individual Pods. Update only Role `read` in namespace `cka-proof` to allow `get` and `list` on `pods` in that namespace.

Keep the existing RoleBinding in namespace `cka-proof` unchanged.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
