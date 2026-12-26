Inspect the failed `etcdctl` command in `/root/cka-recovery/client.txt`. Correct the TLS client flags and save successful endpoint health output to `~/health.txt` while leaving the `etcd` member running.

Verify the certificate paths under `/etc/kubernetes/pki/etcd` before running the health check.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
