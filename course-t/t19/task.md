Inspect the failed `etcdctl` command in `/root/cka-recovery/client.txt`. Correct the TLS client flags and save successful endpoint health output to `~/health.txt` while leaving the `etcd` member running.

Verify the certificate paths under `/etc/kubernetes/pki/etcd` before running the health check.

Select **Check** when finished.

<details><summary>Tip</summary>

Compare the issuer to the CA file in the client command.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate client trust from peer trust. Verify the CA and client certificate against the client listener, then run endpoint health. A handshake failure occurs before the key read.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `cert`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cat /root/cka-recovery/client.txt
cd /etc/kubernetes/pki/etcd
openssl x509 -in server.crt -noout -issuer
etcdctl --endpoints=https://127.0.0.1:2379 --cacert=ca.crt --cert=healthcheck-client.crt --key=healthcheck-client.key endpoint health > ~/health.txt 2>&1
cat ~/health.txt
```{{copy}}

The etcd CA verifies the server. A client-side TLS error does not justify restoring storage.

**Match the API client endpoint and etcd trust files**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
command:
  - kube-apiserver
  - --etcd-servers=https://127.0.0.1:2379
  - --etcd-cafile=/etc/kubernetes/pki/etcd/ca.crt
  - --etcd-certfile=/etc/kubernetes/pki/apiserver-etcd-client.crt
  - --etcd-keyfile=/etc/kubernetes/pki/apiserver-etcd-client.key
```

</details>

Terminal help: startexam help T19
