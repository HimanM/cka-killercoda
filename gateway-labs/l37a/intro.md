## L37a · Canary weights and the Service port

### Gateway 07   /   Send about one fifth of traffic to canary and the rest to web. Leave replica counts unchanged.

Split cka-gw/shop between web and canary at 80/20 using backend weights. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
