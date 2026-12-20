## L17b · Discovery and reconciliation fail differently

Repair 44   /   The Certificate object is stored. The expected Secret never appears.

cert-manager is installed. Diagnose Certificate shop/site. Correct its issuerRef to the existing self-signed Issuer and verify Secret site-tls.

Select **Check** after solving. For details run `verifyexam L17b`. Read the prompt again with `cat ~/L17b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Follow the certificate request to its issuer.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate registration from reconciliation. A stored resource still needs a healthy controller. Read its conditions, then inspect the referenced issuer or generated object before changing the specification.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operator pattern**. Choose [Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/), then use Ctrl+F for `controller`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop get issuer,certificaterequest
kubectl -n shop edit certificate site
kubectl -n shop get secret site-tls
```{{copy}}

Change spec.issuerRef.name to local.

**Check the served version and CRD establishment**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  versions:
    - name: v1
      served: true
      storage: true
status:
  conditions:
    - type: Established
      status: "True"
```

</details>

Terminal help: `startexam help L17b`
