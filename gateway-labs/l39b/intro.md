## L39b · Repair the parent and terminate TLS

### Gateway 12   /   Add HTTPS for app.example.com with the supplied files. Use Secret edge-tls in the Gateway namespace.

Create Secret edge-tls in cka-gw from ~/tls.crt and ~/tls.key. Add HTTPS listener secure on 443 for app.example.com and attach shop. Keep HTTP. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
