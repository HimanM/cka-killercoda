## L9a · The API points at the wrong database

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 13   /   The API container reports a TLS handshake error while local etcd is healthy.

**Question**

Give the API server flags for etcd CA and client certificate, in order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L9a.answer`

Select **Check** after solving. For details run `verifyexam L9a`. Read the prompt again with `cat ~/L9a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

When the API is unavailable, inspect local containers including exited attempts. Read the newest failed API log and compare the named endpoint or file with the static manifest. A missing container points earlier to kubelet or the manifest directory.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **crictl**. Choose [Debugging Kubernetes nodes with crictl](https://kubernetes.io/docs/tasks/debug/debug-cluster/crictl/), then use Ctrl+F for `crictl logs`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L9a.answer`

```plain
--etcd-cafile --etcd-certfile
```{{copy}}

```bash
sudo grep -- --etcd- /etc/kubernetes/manifests/kube-apiserver.yaml
sudo openssl x509 -in /etc/kubernetes/pki/apiserver-etcd-client.crt \
  -noout -subject -issuer -dates
```{{copy}}

A healthcheck identity may still work when the API client has expired. Trace the client cert, key and CA through their mounts. For a managed, expired kubeadm leaf use kubeadm certs renew apiserver-etcd-client on the correct host, restart the API static Pod as in A2, then check readiness.

</details>

Terminal help: `startexam help L9a`
