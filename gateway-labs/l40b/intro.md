## L40b · Redirect the client or rewrite upstream

### Gateway 14   /   On the original HTTP baseline, forward /app to / on web. The browser must keep its URL.

Change cka-gw/shop to rewrite prefix /app to / on web without a redirect. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
