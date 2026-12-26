On `controlplane`, the Kubernetes API server is unavailable because it points to the wrong etcd endpoint. Inspect `/etc/kubernetes/manifests` and `/root/cka-recovery`, and restore API connectivity to local etcd without changing data or the CA.

Work on `controlplane` and preserve existing etcd data, PKI, and ConfigMap `original` in namespace `cka-proof`.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
