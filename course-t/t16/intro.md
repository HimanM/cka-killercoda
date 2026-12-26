Recover Deployment `web` in namespace `cka-proof` so both replicas become `Ready`. Keep the container image and HTTP `readinessProbe`; the application serves its index at `/` on port `8080`.

Inspect the Pods and events in namespace `cka-proof` before updating Deployment `web`.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
