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

Open kubernetes.io and use **Search this site**. Enter **operator pattern**. Choose [Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/), then use Ctrl+F for `controller`.

**Worked solution**

```bash
kubectl -n shop get issuer,certificaterequest
kubectl -n shop edit certificate site
kubectl -n shop get secret site-tls
```{{copy}}

Change spec.issuerRef.name to local.

</details>

Terminal help: `startexam help L17b`
