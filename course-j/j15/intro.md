## J15 · Run the incident from start to finish

### The checkout client in tools gets a timeout after a policy rollout. The app in shop listens on 8080. Its Service api publishes port 80. Resolve the incident without deleting the isolation policies.

Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
