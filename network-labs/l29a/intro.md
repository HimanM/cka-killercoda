## L29a · A blocked request and a blocked lookup

### Network 09   /   After isolation, clients can resolve api.shop but connections time out. The backend listens on 8080.

Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
