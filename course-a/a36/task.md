CustomResourceDefinitions for cert-manager are installed in the cluster.

- List all CustomResourceDefinitions in the `cert-manager.io` API group and save the output to `~/cert-manager-crds.txt`.
- Retrieve the Kubernetes schema explanation for `certificate.spec.subject` and save the output to `~/cert-subject.txt`.

Select **Check** when finished.

<details><summary>Tip</summary>

Filter CRD names by the `cert-manager.io` suffix and inspect nested fields with `explain` using dotted field paths.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

CustomResourceDefinitions extend the Kubernetes API with new resource kinds whose OpenAPI schema is discoverable directly from the API server using kubectl get crd and kubectl explain.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **custom resource definitions**. Choose [Extend the Kubernetes API with CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/), then use Ctrl+F for `kubectl explain`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   List the installed cert-manager CRDs**

```bash
kubectl get crd | grep cert-manager.io > ~/cert-manager-crds.txt
cat ~/cert-manager-crds.txt
```{{copy}}

Confirm that the output includes `certificates.cert-manager.io`, `certificaterequests.cert-manager.io`, `issuers.cert-manager.io`, and `clusterissuers.cert-manager.io`.

**02   Document the Certificate subject schema**

```bash
kubectl explain certificate.spec.subject > ~/cert-subject.txt
cat ~/cert-subject.txt
```{{copy}}

Verify that `~/cert-subject.txt` lists the `subject` field description and `FIELDS` including `countries` and `organizations`.

**Illustrative Certificate subject excerpt**

```yaml
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: example-cert
spec:
  secretName: example-tls
  subject:
    organizations:
      - Example Org
    countries:
      - US
```{{copy}}

</details>

Terminal help: startexam help A36
