## m9 · Timed case 09

### The shop/api Service selects app=apis and targets 8081. Actual Pods use app=api and listen on 8080. Preserve port 80 and the ClusterIP. Prove /health works from shop/client.

Use the existing api Service. Wait for api and client. Record the Service IP and UID. The backend has /health and the client includes wget.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
