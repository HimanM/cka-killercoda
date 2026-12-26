ServiceAccount `observer` in namespace `studio` cannot watch Deployments across namespaces. Repair ClusterRole `cka-inventory` in place to grant exactly `get`, `list`, and `watch` on `deployments` cluster-wide. Keep ClusterRoleBinding `cka-inventory` and the ClusterRole identity intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
