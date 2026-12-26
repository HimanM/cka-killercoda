Commands using kubeconfig `~/admin-lab.conf` fail even though the cluster is healthy. Repair `~/admin-lab.conf` so `kubectl` queries succeed.

- Do not enable `insecure-skip-tls-verify`.
- Do not modify `/etc/kubernetes/admin.conf` or cluster PKI files.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
