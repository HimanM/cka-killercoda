## T15 · A broken kubelet client rotation

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Worker w2 has a valid clock, reachable API and correct CA. Its kubelet client certificate has expired and the link to the current PEM is stale. Restore this existing identity using the trusted kubeadm control plane.

**Question**

Current kubelet client symlink basename and the resource abbreviation for pending certificate requests

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T15.answer`

Select **Check** after solving. For details run `verifyexam T15`. Read the prompt again with `cat ~/T15.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Restart kubelet again. Confirm Ready, a renewing lease and a new valid client subject. If the CA is externally managed, use the authorized signer. Copying an administrator kubeconfig to a worker grants excessive access.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the kubelet client certificate dates and identity before examining pending requests. Approve only a verified node identity and confirm a new heartbeat after the kubelet reconnects.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubelet certificate rotation**. Choose [Configure Certificate Rotation for the Kubelet](https://kubernetes.io/docs/tasks/tls/certificate-rotation/), then use Ctrl+F for `rotation`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/T15.answer`

```plain
kubelet-client-current.pem csr
```{{copy}}

**Preserve the original state**

On w2, verify the actual node name. Stop the affected kubelet for this lab repair, protect a backup and move aside only the broken client credentials. Leave the serving certificate and other files alone.

```bash
sudo -i
cd /var/lib/kubelet/pki
ls -l kubelet-client*
openssl x509 -in kubelet-client-current.pem -noout -subject -dates
systemctl stop kubelet
mkdir -m 700 /root/w2-client
mv /etc/kubernetes/kubelet.conf /root/w2-client/
mv kubelet-client* /root/w2-client/
```{{copy}}

**Create a replacement with the exact node name**

On a healthy control plane with the original signing CA and configuration, run as root. The node name must match the existing Node object. Verify the resulting server URL and cluster CA before securely transferring this kubeconfig to w2.

```bash
umask 077
kubeadm kubeconfig user --config /root/original.yaml \
  --org system:nodes --client-name system:node:w2 > /root/w2.conf
```{{copy}}

Install the transferred file at /etc/kubernetes/kubelet.conf as root with mode 0600. Start kubelet. Inspect its journal, pending CSRs and the new link. After rotation creates a valid PEM, replace the two embedded client data fields in that user entry with these paths.

**kubeconfig user fragment**

```yaml
client-certificate: /var/lib/kubelet/pki/kubelet-client-current.pem
client-key: /var/lib/kubelet/pki/kubelet-client-current.pem
```{{copy}}

Restart kubelet again. Confirm Ready, a renewing lease and a new valid client subject. If the CA is externally managed, use the authorized signer. Copying an administrator kubeconfig to a worker grants excessive access.

</details>

Terminal help: `startexam help T15`
