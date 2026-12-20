## q8 · Application repair

**Namespace** `repair`

### Create Role observe with one rule for get and list on core Pods only. Bind it to ServiceAccount audit via RoleBinding audit-read. Confirm Pod list and denied Secret read.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
