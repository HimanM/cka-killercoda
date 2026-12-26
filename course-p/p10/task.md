**Written checkpoint.** No cluster resources are provisioned.

With `cert-manager` running, issue a self-signed certificate for `store.lab` in namespace `shop` using a namespaced `Issuer` and a `Certificate`. Verify the resulting `Secret` without exposing its private key.

### Question

Two namespaced kinds to create in order, followed by the resulting credential kind

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/P10.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

A self-signed test leaf has no automatic public trust. Use this to practice reconciliation. A production endpoint needs an appropriate trust chain and issuer policy.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate registration from reconciliation. A stored resource still needs a healthy controller. Read its conditions, then inspect the referenced issuer or generated object before changing the specification.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operator pattern**. Choose [Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/), then use Ctrl+F for `controller`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P10.answer`

```plain
Issuer Certificate Secret
```{{copy}}

**store-cert.yaml**

```yaml
apiVersion: cert-manager.io/v1
kind: Issuer
metadata:
  name: lab-self
  namespace: shop
spec:
  selfSigned: {}
---
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: demo-store
  namespace: shop
spec:
  secretName: demo-store-tls
  dnsNames:
    - store.lab
  issuerRef:
    name: lab-self
    kind: Issuer
    group: cert-manager.io
```{{copy}}

**Read the public output**

```bash
kubectl apply -f store-cert.yaml
kubectl -n shop wait --for=condition=Ready issuer/lab-self --timeout=90s
kubectl -n shop wait --for=condition=Ready certificate/demo-store \
  --timeout=120s
kubectl -n shop get secret demo-store-tls -o jsonpath='{.data.tls\.crt}' |
  base64 -d | openssl x509 -noout -issuer -dates -ext subjectAltName
```{{copy}}

A working controller writes the TLS Secret named in spec.secretName. If readiness stalls, describe the Certificate and inspect CertificateRequests, the Issuer status and controller events. The DNS SAN must include store.lab.

A self-signed test leaf has no automatic public trust. Use this to practice reconciliation. A production endpoint needs an appropriate trust chain and issuer policy.

</details>

Terminal help: startexam help P10
