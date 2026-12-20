## T19 · Diagnose an unhealthy etcd TLS client

Native two-node lab. Inspect the failed client in /root/cka-recovery/client.txt. Save successful endpoint health output to ~/health.txt. Leave the member running.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T19`. Read the prompt again with `cat ~/T19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the issuer to the CA file in the client command.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate client trust from peer trust. Verify the CA and client certificate against the client listener, then run endpoint health. A handshake failure occurs before the key read.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `cert`. Confirm version-specific flags with etcdctl or etcdutl help on the lab host.

**Worked solution**

```bash
cat /root/cka-recovery/client.txt
cd /etc/kubernetes/pki/etcd
openssl x509 -in server.crt -noout -issuer
etcdctl --endpoints=https://127.0.0.1:2379 --cacert=ca.crt --cert=healthcheck-client.crt --key=healthcheck-client.key endpoint health > ~/health.txt 2>&1
cat ~/health.txt
```{{copy}}

The etcd CA verifies the server. A client-side TLS error does not justify restoring storage.

</details>

Terminal help: `startexam help T19`
