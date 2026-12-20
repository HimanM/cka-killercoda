## X13a · An API exists but nothing reconciles

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   kubectl reports no matches for kind Issuer. The chart release exists. Decide whether the API is missing, still registering or being called with the wrong version.

**Question**

Give the CRD condition and the kubectl command word to discover the served kind

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X13a.answer`

Select **Check** after solving. For details run `verifyexam X13a`. Read the prompt again with `cat ~/X13a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A Ready operator and an Established CRD can coexist with a broken individual resource. Check conditions on the specific object and its generated child.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare group, served version and kind with API discovery. A missing mapping is earlier than reconciliation. Wait for the definition to be Established before retrying the custom object.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **custom resource definitions**. Choose [Extend the Kubernetes API with CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/), then use Ctrl+F for `served`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X13a.answer`

```plain
Established api-resources
```{{copy}}

**Answer A   Check the contract**

```bash
alias k=kubectl
k api-resources --api-group=cert-manager.io
k get crd issuers.cert-manager.io -o yaml
k wait --for=condition=Established crd/issuers.cert-manager.io \
  --timeout=60s
k explain issuer --api-version=cert-manager.io/v1
```{{copy}}

If missing, install the matching CRDs through the ownership model in P9. If present, use a served version and verify the kind’s spelling. A failed wait calls for inspection of the CRD’s conditions.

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

Terminal help: `startexam help X13a`
