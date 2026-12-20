## L35b · Create the listener and attach the route

### Gateway 04   /   Route all matching requests through http to web on Service port 80.

Create HTTPRoute shop in cka-gw attached to edge/http for app.example.com. Confirm web answers at /. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
