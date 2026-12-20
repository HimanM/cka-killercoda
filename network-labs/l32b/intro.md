## L32b · Name resolution and proxy bootstrap

### Network 20   /   A new kube-proxy-free cluster has no Service forwarding. Cilium tries the Kubernetes Service IP during startup.

Adapted lab. Offline bootstrap case. Inspect ~/bootstrap.txt. Correct ~/values.yaml for direct API access without reintroducing kube-proxy. Use unquoted keys. Do not replace the outer CNI.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
