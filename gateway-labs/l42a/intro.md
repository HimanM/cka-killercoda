## L42a · Missing references and empty backends

### Gateway 17   /   The route names web-typo. Resolve BackendNotFound without creating another Service.

Repair cka-gw/shop to reference web on its published port 80. Leave the existing Service intact. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
