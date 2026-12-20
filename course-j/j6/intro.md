## J6 · Three different failures in one Service

### Service track in trace-one should reach store on its named port http. The Pod has label app=catalog and port http is 80. The Service currently selects app=track and sends requests to 8080. Explain why Ready alone cannot prove the fix.

Repair track in place. The store Pod and a probe are provided.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
