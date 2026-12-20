## L6a · Two ways to lose policy connectivity

### Repair 10   /   Default deny was applied to both namespaces. Adding an API ingress allow did not restore traffic.

Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
