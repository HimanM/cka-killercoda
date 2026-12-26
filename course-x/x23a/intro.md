Deployment `api` in namespace `shop` needs `95` seconds to initialize, and its liveness probe currently interrupts startup. Add an HTTP startup probe for `/started` on port `8080` with a nominal `120`-second allowance.

Preserve the existing readiness and liveness probes on Deployment `api` in namespace `shop`, and restore both replicas.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
