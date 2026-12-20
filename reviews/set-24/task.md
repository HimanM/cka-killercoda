## L22a · A certificate for the former address

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 41   /   The API moved to 10.0.0.12. Its leaf certificate covers only 10.0.0.11. Retain the original CA.

**Question**

Give the missing IP and the kubeadm apiServer field for extra SANs

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L22a.answer`

Select **Check** after solving. For details run `verifyexam L22a`. Read the prompt again with `cat ~/L22a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the issuer, validity dates and subject alternative names against the endpoint the client actually uses. Renewal preserves existing identity attributes. A missing leaf or changed address requires the matching signing workflow.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm certificates**. Choose [Certificate Management with kubeadm](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/), then use Ctrl+F for `renew`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L22a.answer`

```plain
10.0.0.12 certSANs
```{{copy}}

```bash
sudo openssl x509 -in /etc/kubernetes/pki/apiserver.crt \
  -noout -ext subjectAltName
sudo kubeadm config validate --config /root/recovery.yaml
```{{copy}}

Verify the intended endpoint and all DNS aliases. Add the required SANs to the reviewed kubeadm configuration. Renewal normally retains the old attributes. Back up and move the existing leaf pair out of the way before regeneration as in A2. Reload and verify TLS using the intended name.

A new root would break existing trust. Keep all still-required DNS names and the internal Service address.

</details>

Terminal help: `startexam help L22a`
