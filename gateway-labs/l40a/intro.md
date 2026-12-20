## L40a · Redirect the client or rewrite upstream

### Gateway 13   /   After HTTPS succeeds, redirect HTTP clients permanently and retain their request path.

Keep HTTPS routing to web. Add a separate route redirect on http for app.example.com, returning 301 to HTTPS with the original path. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
