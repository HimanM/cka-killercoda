## T19 · Diagnose an unhealthy etcd TLS client

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

etcdctl reports an unhealthy cluster. The final error says context deadline exceeded. The API still serves requests. Two clients used different certificate flags. Diagnose the inner errors before deciding whether data recovery is warranted.

**Question**

Three etcdctl TLS flags for trusted CA, client certificate and private key

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T19.answer`

Select **Check** after solving. For details run `verifyexam T19`. Read the prompt again with `cat ~/T19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

In the TLS lab the first two cases both ended with an unhealthy result. Supplying the correct CA and client pair restored endpoint health with no restart and no database change.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate client trust from peer trust. Verify the CA and client certificate against the client listener, then run endpoint health. A handshake failure occurs before the key read.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operating etcd clusters**. Choose [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/), then use Ctrl+F for `cert`. Check version-specific flags with etcdctl or etcdutl help on the host.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T19.answer`

```plain
--cacert --cert --key
```{{copy}}

**Match the client to the server it contacts**

```bash
sudo -i
cd /etc/kubernetes
grep -- --etcd- manifests/kube-apiserver.yaml
grep -E 'client-urls|trusted-ca|client-cert-auth' manifests/etcd.yaml
cd pki/etcd
openssl x509 -in healthcheck-client.crt -noout -issuer -dates
openssl verify -purpose sslclient -CAfile ca.crt healthcheck-client.crt
```{{copy}}

In this stacked lab, the etcd CA verifies the server and signs the health-check client. Use actual mount paths and the authorized identity. A cluster can use separate client and server trust roots.

**One complete request with no helper**

```bash
etcdctl --endpoints=https://127.0.0.1:2379 \
  --cacert=ca.crt --cert=healthcheck-client.crt \
  --key=healthcheck-client.key endpoint health
```{{copy}}

Inner error · What to check first  

tls: certificate required · The server requested a client identity. Supply the client certificate and its matching private key. A CA file alone cannot authenticate this client.  

x509: certificate signed by unknown authority · The client could not verify the server chain in this experiment. Compare the etcd trust root with the Kubernetes API root.  

Certificate valid for another name · Compare server SANs with the exact client URL. Use a verified advertised identity.  

Connection refused · Check the listener, process, address and port before troubleshooting the trust chain.  

In the TLS lab the first two cases both ended with an unhealthy result. Supplying the correct CA and client pair restored endpoint health with no restart and no database change.

</details>

Terminal help: `startexam help T19`
