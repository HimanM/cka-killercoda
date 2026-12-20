**N2 · Fix a Service with no traffic**

#### In shop, Pods carry app=api and listen on 8080. Service api selects app=apis and maps 80 to 8000. Preserve its ClusterIP and repair both faults.

Keep api and its IP. The server exposes /health. Test from client.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
