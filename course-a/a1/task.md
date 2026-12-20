## A1 · Read the certificate chain

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The administrator receives an x509 error after a control-plane IP change. Determine whether a renewal, a new serving certificate or a kubeconfig correction will fix it.

**Question**

OpenSSL extension name to check for the new IP

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A1.answer`

Select **Check** after solving. For details run `verifyexam A1`. Read the prompt again with `cat ~/A1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Renewal copies existing certificate attributes. It will not add the missing SAN. Do not replace the cluster CA or disable verification to suppress a hostname error.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the issuer, validity dates and subject alternative names against the endpoint the client actually uses. Renewal preserves existing identity attributes. A missing leaf or changed address requires the matching signing workflow.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm certificates**. Choose [Certificate Management with kubeadm](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/), then use Ctrl+F for `renew`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A1.answer`

```plain
subjectAltName
```{{copy}}

**Compare the URL, clock and presented certificate**

```bash
date -u
kubectl config view --minify | grep server
openssl s_client -connect 10.0.0.11:6443 -servername api.lab \
  </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer \
  -dates -ext subjectAltName
sudo kubeadm certs check-expiration
```{{copy}}

Connection · Identity and trust  

kubectl to API · The server presents apiserver.crt. The kubeconfig trusts the cluster CA. The client may present its own certificate or token.  

API to etcd · The API uses apiserver-etcd-client. The etcd server presents its own leaf and is normally verified with the etcd CA.  

API to kubelet · The API uses apiserver-kubelet-client for operations such as logs and exec. Check node port 10250 too.  

etcd to etcd · Peer certificates protect member traffic on 2380. A working client on 2379 does not prove peer connectivity.  

**Worked answer**

The error names 10.0.0.12, but the leaf includes only api.lab and 10.0.0.11. If api.lab is the correct stable endpoint, resolve it and use that trusted name in the client config. If the new IP is required, generate a serving leaf with that SAN using the original CA and verified configuration.

```bash
openssl s_client -connect 10.0.0.12:6443 -servername api.lab \
  -verify_hostname api.lab -CAfile /etc/kubernetes/pki/ca.crt \
  -verify_return_error </dev/null
```{{copy}}

Renewal copies existing certificate attributes. It will not add the missing SAN. Do not replace the cluster CA or disable verification to suppress a hostname error.

**Trace the API certificate to its mounted files**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
command:
  - kube-apiserver
  - --tls-cert-file=/etc/kubernetes/pki/apiserver.crt
  - --tls-private-key-file=/etc/kubernetes/pki/apiserver.key
  - --client-ca-file=/etc/kubernetes/pki/ca.crt
```

</details>

Terminal help: `startexam help A1`
