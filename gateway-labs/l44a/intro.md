## L44a · Find the controller outside kube-system

### Gateway 21   /   There is no Gateway controller in kube-system. Locate it without modifying the cluster.

Save the controller namespace and Deployment name separated by a space in ~/controller. Make no changes. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
