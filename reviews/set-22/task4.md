## L17b · Discovery and reconciliation fail differently

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 44   /   The Certificate object is stored. The expected Secret never appears.

**Question**

Which cert-manager resource kind normally follows a Certificate when issuance starts?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L17b.answer`

Select **Check** after solving. For details run `verifyexam L17b`. Read the prompt again with `cat ~/L17b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate registration from reconciliation. A stored resource still needs a healthy controller. Read its conditions, then inspect the referenced issuer or generated object before changing the specification.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operator pattern**. Choose [Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/), then use Ctrl+F for `controller`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L17b.answer`

```plain
CertificateRequest
```{{copy}}

```bash
alias k=kubectl
k -n shop describe certificate shop-tls
k -n shop get certificaterequest,issuer
k -n cert-manager logs deploy/cert-manager --tail=40
```{{copy}}

Read the reported reason. An Issuer reference is namespace-local. Restore the intended issuer or correct the reference to an existing ClusterIssuer when authorized. Verify Ready=True and the Secret type without printing key material.

The API stores a custom resource. Its controller carries out the desired operation. Verify both.

</details>

Terminal help: `startexam help L17b`
