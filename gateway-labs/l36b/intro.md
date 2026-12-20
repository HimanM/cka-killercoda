## L36b · An exact path and a beta header

### Gateway 06   /   Start again from G2. Only requests with X-Version set to beta should reach canary.

Edit cka-gw/shop. Route only X-Version: beta to canary. Keep web as fallback. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
