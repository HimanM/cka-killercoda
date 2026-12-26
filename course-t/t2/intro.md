The API server on `controlplane` repeatedly exits during startup. Diagnose its dependency configuration and restore API readiness without modifying `etcd` data or the CA (reference manifests are in `/root/cka-recovery`).

Inspect the current state on `controlplane` before making changes.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
