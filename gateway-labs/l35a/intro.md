## L35a · Create the listener and attach the route

### Gateway 03   /   Create Gateway edge with exactly one HTTP listener, http on port 80 for app.example.com.

Create cka-gw/edge using cka-eg with the requested listener. Verify Programmed. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
