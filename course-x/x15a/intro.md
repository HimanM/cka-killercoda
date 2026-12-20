## X15a · Policy directions and port translation

### A   In tools, only Pods with role=reader should initiate connections to app=db in data on TCP 5432. Their DNS is already allowed by a separate rule. Add only the outbound database rule.

Use NetworkPolicy db-out. Do not add a DNS rule to this object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
