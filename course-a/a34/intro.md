#### The studio/observer ServiceAccount cannot watch Deployments across namespaces. Repair ClusterRole cka-inventory in place. Grant exactly get, list and watch on Deployments cluster-wide. Keep its ClusterRoleBinding and all other permissions unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
