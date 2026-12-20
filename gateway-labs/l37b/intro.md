## L37b · Canary weights and the Service port

### Gateway 08   /   An existing Service api publishes 8081 and targets container port 80. Traffic through the route fails.

Repair the backend port of cka-gw/shop. Use Service api and keep targetPort 80. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
