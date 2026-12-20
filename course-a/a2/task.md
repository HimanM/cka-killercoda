## A2 · Renew or recover a missing leaf

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

On a kubeadm lab node, the serving certificate expired. In a second exercise, the pair is missing but the original CA and saved cluster configuration are intact. Repair only the affected files.

**Question**

kubeadm certs subcommand for an expired intact pair, then init phase group for a missing pair

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A2.answer`

Select **Check** after solving. For details run `verifyexam A2`. Read the prompt again with `cat ~/A2.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A missing scheduler.conf calls for kubeadm init phase kubeconfig scheduler with the verified config. A missing CA key requires its original backup or a planned trust migration. A new CA breaks existing trust.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the issuer, validity dates and subject alternative names against the endpoint the client actually uses. Renewal preserves existing identity attributes. A missing leaf or changed address requires the matching signing workflow.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm certificates**. Choose [Certificate Management with kubeadm](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/), then use Ctrl+F for `renew`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A2.answer`

```plain
renew certs
```{{copy}}

**Case A   The certificate still exists**

```bash
sudo -i
cd /etc/kubernetes
mkdir -m 700 /root/pki-repair
cp -a pki manifests /root/pki-repair/
kubeadm certs check-expiration
kubeadm certs renew apiserver
openssl verify -CAfile pki/ca.crt pki/apiserver.crt
```{{copy}}

**Case B   The leaf pair is absent**

Start with the same protected backup. Verify that the supplied config preserves the original endpoint, advertise address, service subnet, SANs and certificate directory. If half a pair remains, move the orphan into protected storage after identifying it. Use the relevant phase only.

```bash
kubeadm config validate --config /root/original.yaml
kubeadm init phase certs apiserver --config /root/original.yaml
openssl x509 -in pki/apiserver.crt -noout -dates -ext subjectAltName
openssl verify -CAfile pki/ca.crt pki/apiserver.crt
```{{copy}}

**Reload the consumer**

In this single-control-plane lab the API will briefly go down. Inspect crictl ps until the old container is gone before returning the manifest. Wait for a new container ID and confirm readiness.

```bash
mv manifests/kube-apiserver.yaml /root/pki-repair/
crictl ps --name kube-apiserver
# Continue only once the old container has stopped
mv /root/pki-repair/kube-apiserver.yaml manifests/
crictl ps --name kube-apiserver
kubectl --kubeconfig=/etc/kubernetes/admin.conf get --raw=/readyz
```{{copy}}

A missing scheduler.conf calls for kubeadm init phase kubeconfig scheduler with the verified config. A missing CA key requires its original backup or a planned trust migration. A new CA breaks existing trust.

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

Terminal help: `startexam help A2`
