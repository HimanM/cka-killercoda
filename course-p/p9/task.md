## P9 · Install cert-manager from a pinned chart

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Install cert-manager v1.22.0 on a fresh lab cluster with its CRDs. Render the release first and determine which values control CRD installation. Use the cert-manager namespace.

**Question**

Give the cert-manager values override to enable CRD installation

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P9.answer`

Select **Check** after solving. For details run `verifyexam P9`. Read the prompt again with `cat ~/P9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Argo CD used crds.install. This chart uses crds.enabled. Helm accepts many unknown values without complaint. Inspect the rendered kinds before trusting a plausible-looking flag.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect how the chart emits its custom definitions. Helm treats the crds directory differently from ordinary templates. Count kinds in a nonempty render. Read helm template --help for flags and check the release list afterward.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **custom resource definitions**. Choose [Extend the Kubernetes API with CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/), then use Ctrl+F for `CustomResourceDefinition`. Confirm the Helm version and inspect the supplied chart values.

[helm show values](https://helm.sh/docs/helm/helm_show_values/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P9.answer`

```plain
crds.enabled=true
```{{copy}}

**Inspect the selected release**

Chart download for separate practice only. On an exam host use the chart location supplied with the task. Read the installed chart values with helm show values.

```bash
helm repo add jetstack https://charts.jetstack.io
helm repo update jetstack
helm show values jetstack/cert-manager --version "v1.22.0" | grep -A12 '^crds:'
helm template cert-manager jetstack/cert-manager -n cert-manager \
  --version "v1.22.0" --kube-version 1.37.0 --set crds.enabled=true \
  > /tmp/cert-manager.yaml
grep -c '^kind: CustomResourceDefinition' /tmp/cert-manager.yaml
```{{copy}}

In the test render six CRDs appeared. The complete set of 50 objects passed server-side dry run with the namespace present. These are measurements from this chart version. Recheck chart values whenever a task specifies another version.

**Install once and verify**

```bash
helm install cert-manager jetstack/cert-manager --namespace cert-manager \
  --create-namespace --version "v1.22.0" --set crds.enabled=true
kubectl wait --for=condition=Established \
  crd/certificates.cert-manager.io --timeout=60s
kubectl -n cert-manager get deployments
kubectl -n cert-manager rollout status deploy/cert-manager
kubectl -n cert-manager rollout status deploy/cert-manager-webhook
kubectl -n cert-manager rollout status deploy/cert-manager-cainjector
kubectl api-resources --api-group=cert-manager.io
```{{copy}}

**Read the failure correctly**

An unknown resource type suggests discovery or CRD registration. A webhook connection refusal means the API found the resource type but could not reach admission. A created Certificate without a ready Secret points further along the reconciliation path.

Argo CD used crds.install. This chart uses crds.enabled. Helm accepts many unknown values without complaint. Inspect the rendered kinds before trusting a plausible-looking flag.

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

Terminal help: `startexam help P9`
