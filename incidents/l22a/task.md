## L22a · A certificate for the former address

Repair 41   /   The API moved to 10.0.0.12. Its leaf certificate covers only 10.0.0.11. Retain the original CA.

Adapted lab. Use the training CA in ~/pki to issue server.crt for 10.0.0.12 with the existing server.key. Do not modify cluster PKI.

Select **Check** after solving. For details run `verifyexam L22a`. Read the prompt again with `cat ~/L22a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Retain the training CA and key. Check the IP SAN.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the issuer, validity dates and subject alternative names against the endpoint the client actually uses. Renewal preserves existing identity attributes. A missing leaf or changed address requires the matching signing workflow.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm certificates**. Choose [Certificate Management with kubeadm](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/), then use Ctrl+F for `renew`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/pki
echo 'subjectAltName=IP:10.0.0.12' > san
openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial -extfile san -out server.crt
openssl verify -CAfile ca.crt -verify_ip 10.0.0.12 server.crt
```{{copy}}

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

Terminal help: `startexam help L22a`
