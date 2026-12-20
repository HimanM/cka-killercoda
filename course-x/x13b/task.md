## X13b · An API exists but nothing reconciles

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   Issuer lab is accepted in shop. Certificate site in data cannot resolve it. The operator and webhook are healthy. Keep the issuer namespaced.

**Question**

Name the issuer kind and the namespace in which to make it available for this Certificate

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X13b.answer`

Select **Check** after solving. For details run `verifyexam X13b`. Read the prompt again with `cat ~/X13b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A Ready operator and an Established CRD can coexist with a broken individual resource. Check conditions on the specific object and its generated child.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate registration from reconciliation. A stored resource still needs a healthy controller. Read its conditions, then inspect the referenced issuer or generated object before changing the specification.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operator pattern**. Choose [Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/), then use Ctrl+F for `controller`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X13b.answer`

```plain
Issuer data
```{{copy}}

**Answer B   Check reference scope**

```bash
alias k=kubectl
k -n shop get issuer lab
k -n data get issuer lab
k -n data describe certificate site
k -n data get certificaterequests
```{{copy}}

An Issuer is namespaced. Create the authorized equivalent in data with the required local credentials or move the certificate request to the intended namespace if appropriate. Do not blindly duplicate a signing key. Use a ClusterIssuer only when explicitly intended.

```bash
alias k=kubectl
k -n data wait --for=condition=Ready issuer/lab --timeout=90s
k -n data wait --for=condition=Ready certificate/site --timeout=90s
k -n data get certificate site -o jsonpath='{.spec.secretName}{"\n"}'
```{{copy}}

A Ready operator and an Established CRD can coexist with a broken individual resource. Check conditions on the specific object and its generated child.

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

Terminal help: `startexam help X13b`
