Render the Helm chart in `~/chart` as release `cd` in namespace `shop` to `~/render.yaml`, omitting the `CustomResourceDefinition` while retaining Deployment `server`.

Inspect `~/chart/values.yaml` and `~/chart/templates` to omit the templated CRD during rendering.

Select **Check** when finished.

<details><summary>Tip</summary>

A chart can render CRDs from templates as well.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect how the chart emits its custom definitions. Helm treats the crds directory differently from ordinary templates. Count kinds in a nonempty render. Read helm template --help for flags and check the release list afterward.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **custom resource definitions**. Choose [Extend the Kubernetes API with CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/), then use Ctrl+F for `CustomResourceDefinition`. Confirm the Helm version and inspect the supplied chart values.

[helm template](https://helm.sh/docs/helm/helm_template/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
helm template cd ~/chart -n shop --skip-crds --set installCRDs=false > ~/render.yaml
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

Terminal help: startexam help L18b
