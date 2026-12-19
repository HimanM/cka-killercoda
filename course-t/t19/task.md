## T19 · Diagnose an unhealthy etcd TLS client

Native two-node lab. Inspect the failed client in /root/cka-recovery/client.txt. Save successful endpoint health output to ~/health.txt. Leave the member running.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T19`. Read the prompt again with `cat ~/T19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the issuer to the CA file in the client command.

</details>

<details><summary>Solution and commands</summary>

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
