**Written checkpoint.** No cluster resources are provisioned.

The scheduler client kubeconfig is missing while the API server is healthy. Regenerate only that missing client configuration using the existing CA and node configuration without overwriting working files.

### Question

Two arguments after kubeadm init phase for just the missing client

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A21.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

On a brand-new disposable build, certs ca creates the Kubernetes trust root and certs all handles the broader PKI. Neither operation repairs a missing scheduler.conf as directly as the scheduler kubeconfig phase.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the issuer, validity dates and subject alternative names against the endpoint the client actually uses. Renewal preserves existing identity attributes. A missing leaf or changed address requires the matching signing workflow.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm certificates**. Choose [Certificate Management with kubeadm](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/), then use Ctrl+F for `renew`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A21.answer`

```plain
kubeconfig scheduler
```{{copy}}

**01   Determine which credential is missing**

```bash
sudo -i
cd /etc/kubernetes
ls -l pki/ca.crt pki/ca.key scheduler.conf
kubeadm certs check-expiration
kubeadm init phase kubeconfig --help
```{{copy}}

A component kubeconfig embeds a client credential. An API serving leaf is a certificate and private key pair. If just one half remains, back up both paths and move the orphan aside before regeneration. External CA mode requires the external signing process.

**02   Create only the missing client file**

```bash
kubeadm config validate --config /root/recovery.yaml
kubeadm init phase kubeconfig scheduler --config /root/recovery.yaml
kubectl --kubeconfig=scheduler.conf config view --minify
```{{copy}}

For other missing files the matching subphases are admin, controller-manager and kubelet. On a remote worker, inspect and repair the worker kubelet client configuration directly. The admin kubeconfig copied to a previous user directory can still hold an older certificate.

**03   Reload a static scheduler and confirm a new identity**

```bash
mkdir -m 700 /root/scheduler-hold
mv manifests/kube-scheduler.yaml /root/scheduler-hold/
crictl ps --name kube-scheduler
```{{copy}}

Wait until the old container exits. Use the configured staticPodPath. Restore exactly the file you moved, then inspect the new container and lease.

```bash
mv /root/scheduler-hold/kube-scheduler.yaml manifests/
crictl ps -a --name kube-scheduler
kubectl --kubeconfig=admin.conf -n kube-system get lease kube-scheduler -o yaml
```{{copy}}

On a brand-new disposable build, certs ca creates the Kubernetes trust root and certs all handles the broader PKI. Neither operation repairs a missing scheduler.conf as directly as the scheduler kubeconfig phase.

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

Terminal help: startexam help A21
