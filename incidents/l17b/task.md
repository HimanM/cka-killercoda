## L17b · Discovery and reconciliation fail differently

Repair 44   /   The Certificate object is stored. The expected Secret never appears.

cert-manager is installed. Diagnose Certificate shop/site. Correct its issuerRef to the existing self-signed Issuer and verify Secret site-tls.

Select **Check** after solving. For details run `verifyexam L17b`. Read the prompt again with `cat ~/L17b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Follow the certificate request to its issuer.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop get issuer,certificaterequest
kubectl -n shop edit certificate site
kubectl -n shop get secret site-tls
```{{copy}}

Change spec.issuerRef.name to local.

</details>

Terminal help: `startexam help L17b`
