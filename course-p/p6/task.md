## P6 · Install an operator and prove it works

Install the Book operator from the local files on controlplane. Establish the namespaced books.lab.example CRD, deploy the controller, then create the atlas Book in shop.

Use the supplied /opt/books/crds.yaml, /opt/books/controller Helm chart and /opt/books/sample.yaml. The tools and shop namespaces already exist. Install the release as librarian in tools. Leave the sample at one replica and verify the Book owns the ready shop/atlas Deployment.

Select **Check** after solving. For details run `verifyexam P6`. Read the prompt again with `cat ~/P6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Registration makes the API available. Reconciliation requires a running controller. Compare the Book UID with the controller owner reference on its child.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

The Established condition confirms API registration. The Book becomes Ready only after the controller creates its child Deployment and the replica becomes available. Check the child owner UID and the observed generation to exclude stale results.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **operator pattern**. Choose [Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/), then use Ctrl+F for `controller`.

[helm install](https://helm.sh/docs/helm/helm_install/) · [Custom resources](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Inspect the supplied files and register the API first. The chart contains the controller and its permissions. It does not install the CRD.

```bash
ls /opt/books
kubectl apply -f /opt/books/crds.yaml
kubectl wait --for=condition=Established crd/books.lab.example --timeout=60s
kubectl api-resources --api-group=lab.example
kubectl explain book.spec --api-version=lab.example/v1
```{{copy}}

Install the local chart in tools. Its service account has a RoleBinding in shop. Wait for the controller before creating the Book.

```bash
helm show values /opt/books/controller
helm install librarian /opt/books/controller -n tools
kubectl -n tools rollout status deploy/librarian --timeout=120s
kubectl -n shop apply -f /opt/books/sample.yaml
kubectl -n shop wait --for=condition=Ready book/atlas --timeout=120s
```{{copy}}

Check the child and compare the two UIDs. They must match. Confirm one available replica and a current observedGeneration. If Ready times out, look for a missing RoleBinding, a forbidden operation or a failed image pull.

```bash
kubectl -n shop get book atlas -o yaml
kubectl -n shop get deploy atlas -o yaml
kubectl -n tools logs deploy/librarian --tail=30
kubectl -n shop get events --sort-by=.metadata.creationTimestamp
```{{copy}}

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
