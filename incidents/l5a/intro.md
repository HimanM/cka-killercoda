## L5a · Namespace failure or DNS outage

### Repair 08   /   A client in tools resolves api.shop but fails to resolve api. Clients in shop use api successfully.

In tools, fix Deployment probe-client HEALTH_URL to http://api.shop/ and confirm its logs show ok. Keep clients in their own namespaces.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
