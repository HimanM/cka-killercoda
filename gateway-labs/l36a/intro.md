## L36a · An exact path and a beta header

### Gateway 05   /   Send exactly /health to api and everything else to web. No rewrite is allowed.

Edit cka-gw/shop. Only exact /health goes to api. Keep the fallback to web. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
