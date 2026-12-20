## L47a · Distinguish two port failures

### Gateway 27   /   A backendRef uses the Pod port 8080 while the Service publishes 80. The route reports a reference problem.

Repair cka-gw/shop to reference web on its published port 80. Leave the existing Service intact. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
