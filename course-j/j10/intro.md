## J10 · A DNS timeout after isolation

### Only clients in tools time out after a new policy. A direct Service IP works. A Pod in shop resolves the same name. Another worker uses a local resolver address. Decide whether to edit CoreDNS.

Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
