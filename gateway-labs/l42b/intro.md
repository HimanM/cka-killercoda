## L42b · Missing references and empty backends

### Gateway 18   /   The name is now correct but web selects app=wrong. No healthy backend receives the request.

Repair cka-gw/web in place. Keep the existing route. Test a real response through the proxy. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
