Audit and renew the serving certificate for `kube-apiserver` on `controlplane`.

- Check cluster certificate expiration and save the pre-renewal line for `apiserver` to `~/apiserver-cert-expiry.txt`.
- Renew only the `apiserver` certificate without renewing `apiserver-kubelet-client` or other certificates.
- Ensure the running API server on `127.0.0.1:6443` serves the renewed certificate and the cluster remains healthy.

Select **Check** when finished.

<details><summary>Tip</summary>

Save the `kubeadm` expiration output before renewing, renew only `apiserver`, then trigger a static Pod restart so `kube-apiserver` reloads the updated certificate from disk.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Renewing a certificate on disk with kubeadm does not automatically reload TLS files inside a running static Pod; you must also restart the kube-apiserver container and verify the served serial.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **certificate management with kubeadm**. Choose [Certificate Management with kubeadm](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/), then use Ctrl+F for `kubeadm certs renew`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Record pre-renewal expiration and inspect serials**

```bash
kubeadm certs check-expiration | grep -E '^apiserver\s' > ~/apiserver-cert-expiry.txt
cat ~/apiserver-cert-expiry.txt
openssl x509 -in /etc/kubernetes/pki/apiserver.crt -noout -serial -enddate
openssl x509 -in /etc/kubernetes/pki/apiserver-kubelet-client.crt -noout -serial
```{{copy}}

Capture the `apiserver` line before renewal so `~/apiserver-cert-expiry.txt` reflects the pre-renewal state.

**02   Renew only the apiserver certificate**

```bash
kubeadm certs renew apiserver
openssl x509 -in /etc/kubernetes/pki/apiserver.crt -noout -serial -enddate
openssl x509 -in /etc/kubernetes/pki/apiserver-kubelet-client.crt -noout -serial
```{{copy}}

Renewing `apiserver` alone leaves `apiserver-kubelet-client.crt` and other PKI files unchanged.

**03   Restart kube-apiserver to serve the new certificate**

```bash
crictl ps --name kube-apiserver
mv /etc/kubernetes/manifests/kube-apiserver.yaml /tmp/kube-apiserver.yaml
sleep 5
mv /tmp/kube-apiserver.yaml /etc/kubernetes/manifests/kube-apiserver.yaml
openssl s_client -connect 127.0.0.1:6443 -servername kubernetes </dev/null 2>/dev/null | openssl x509 -noout -serial
kubectl get --raw=/readyz
```{{copy}}

Moving the static Pod manifest out and back forces kubelet to recreate `kube-apiserver` with the renewed certificate.

**Static Pod TLS flag reference**

```yaml
command:
  - kube-apiserver
  - --tls-cert-file=/etc/kubernetes/pki/apiserver.crt
  - --tls-private-key-file=/etc/kubernetes/pki/apiserver.key
```{{copy}}

</details>

Terminal help: startexam help A38
