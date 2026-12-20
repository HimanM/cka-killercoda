## L43b · Pending address or absent controller

### Gateway 20   /   An existing class has no current acceptance. The authorized task says the controller Deployment was scaled to zero. Restore one replica.

Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
