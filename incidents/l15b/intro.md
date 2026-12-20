## L15b · Find the failing virtual host

### Repair 31   /   The Gateway serves a valid certificate for one site. A second hostname reports a mismatch.

Repair the certificate reference on the second HTTPS listener secure for store.lab. Use the supplied shop-tls Secret and preserve app.example.com. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
