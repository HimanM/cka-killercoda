## N23 · Give an external database a Service name

### In shop, expose an external database at 192.0.2.40 through selectorless Service legacy-db. Use TCP 5432 with port name db.

Name the EndpointSlice legacy-db-1, mark the endpoint ready and use lab.example.com as its manager. The address is for configuration only.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
