## X23a · Startup failures and blocked maintenance

### A   Deployment shop/api needs 95 seconds to initialize. Liveness currently interrupts startup. Add an HTTP startup probe for /started on port 8080 with a nominal two-minute allowance.

Preserve the existing readiness and liveness checks. Restore both replicas.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
