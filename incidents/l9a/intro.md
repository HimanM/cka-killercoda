On `controlplane`, the Kubernetes API server fails to connect to local etcd due to a TLS configuration mismatch. Compare `/etc/kubernetes/manifests` with `/root/cka-recovery` and restore full API readiness without changing data or the CA.

Work on `controlplane` and preserve existing etcd data, PKI, and ConfigMap `original` in namespace `cka-proof`.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
