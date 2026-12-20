## m4 · Timed case 04

Render chart argo/argo-cd version 10.20.12 for release fleet in ops. Save /tmp/fleet.yaml. No CRDs may appear. Leave the release list unchanged.

Use the supplied ~/cka-mock/argo-cd-10.20.12.tgz in place of the repository reference. Check compares the complete resource inventory and the release list in ops. Do not install anything.

Select **Check** after solving. For details run `verifyexam m4`. Read the prompt again with `cat ~/m4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The chart templates can still emit CRDs when --skip-crds is set.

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
cd ~/cka-mock
helm list -n ops
helm show values argo-cd-10.20.12.tgz | grep -A5 '^crds:'
helm template fleet argo-cd-10.20.12.tgz -n ops --kube-version 1.37.0 --set crds.install=false > /tmp/fleet.yaml
grep -c '^kind:' /tmp/fleet.yaml
grep -c '^kind: CustomResourceDefinition' /tmp/fleet.yaml
helm list -n ops
```{{copy}}

Expect 55 resources, zero CRDs and no release changes. The second grep returns status 1 with zero matches.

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

Terminal help: `startexam help m4`
