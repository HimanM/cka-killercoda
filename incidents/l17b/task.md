In namespace `shop`, Certificate `site` is stored but Secret `site-tls` never appears. Diagnose Certificate `site` and update its `issuerRef` to the existing self-signed Issuer `local` until Secret `site-tls` is ready.

`cert-manager` is installed on this cluster; inspect Certificate `site` and Issuer resources in namespace `shop`.

Select **Check** when finished.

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

Terminal help: startexam help L17b
