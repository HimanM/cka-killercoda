## L34a · Find the implementation and register its class

### Gateway 01   /   Identify the Gateway kinds and controllers available on the current cluster. Leave it unchanged.

Save the served gateway.networking.k8s.io resource names to ~/resources using kubectl api-resources -o name, and the cka-eg controllerName to ~/controller. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
