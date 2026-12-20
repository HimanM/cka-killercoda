## D20 · Deploy an additional scheduler

### In placement, install a second scheduler from ~/deployment.yaml and ~/scheduler.yaml. Use profile audit-scheduler, ConfigMap audit-scheduler with key config.yaml and Lease audit-lock in placement. Bind the original invoice Pod through that scheduler. Do not change the default scheduler. ServiceAccount and RBAC are prepared.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
