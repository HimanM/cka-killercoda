## P6 · Install an operator and prove it works

An offline lab supplies /opt/books/crds.yaml, a controller chart and a sample custom resource. Install the operator in tools. Confirm that the namespaced Book resource in shop is reconciled.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Condition required for a CRD to finish registration, then the controller workload kind used by this lab

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P6.answer`

Select **Check** after solving. For details run `verifyexam P6`. Read the prompt again with `cat ~/P6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Confirm the group, plural, scope and served version on the actual cluster. Deleting a CRD can delete all of its instances. It is a dangerous response to a controller problem.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate registration from reconciliation. A stored resource still needs a healthy controller. Read its conditions, then inspect the referenced issuer or generated object before changing the specification.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operator pattern**. Choose [Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/), then use Ctrl+F for `controller`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P6.answer`

```plain
Established Deployment
```{{copy}}

**Identify the moving parts**

The CRD registers a schema and REST endpoint. A Book is an instance stored by the API. The controller watches those instances and creates or updates other resources. A successful create alone proves only that the API accepted the object.

```bash
kubectl apply -f /opt/books/crds.yaml
kubectl wait --for=condition=Established crd/books.lab.example \
  --timeout=60s
kubectl api-resources --api-group=lab.example
kubectl explain book.spec --api-version=lab.example/v1
helm show values /opt/books/controller
helm install librarian /opt/books/controller -n tools --create-namespace
kubectl -n tools rollout status deploy/librarian
kubectl -n shop apply -f /opt/books/sample.yaml
```{{copy}}

This illustrative chart contains no CRDs and creates Deployment librarian. Its sample named atlas owns a Deployment of the same name. The controller reports a Ready condition.

**Prove reconciliation**

```bash
kubectl -n shop get book atlas -o yaml
kubectl -n shop describe book atlas
kubectl -n shop get deployment atlas -o yaml
kubectl -n tools logs deploy/librarian --tail=50
```{{copy}}

Compare the child ownerReference UID with the Book UID, inspect ready replicas and compare observedGeneration with metadata.generation when supplied. If there is no child, check the watch namespace and controller RBAC.

**Real resource discovery exercise**

```bash
kubectl get crd -o name | grep '\.cert-manager\.io$' | sort
kubectl explain certificate.spec.issuerRef --api-version=cert-manager.io/v1
```{{copy}}

Confirm the group, plural, scope and served version on the actual cluster. Deleting a CRD can delete all of its instances. It is a dangerous response to a controller problem.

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

Terminal help: `startexam help P6`
