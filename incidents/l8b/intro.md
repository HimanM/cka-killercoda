Pod `waiting` in namespace `cka-proof` remains `Pending` with no scheduling events. On `controlplane`, inspect `/root/cka-recovery` and restore scheduling so Pod `waiting` starts without recreating the workload.

Preserve Pod `waiting` and ConfigMap `original` in namespace `cka-proof`.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
