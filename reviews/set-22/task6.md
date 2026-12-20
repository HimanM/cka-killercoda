## L18b · Argo CD packaging decisions

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 29   /   Render the chart with existing CRDs managed separately. A previous render still contains a CustomResourceDefinition.

**Question**

Give the Argo CD value to prevent installing templated CRDs

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L18b.answer`

Select **Check** after solving. For details run `verifyexam L18b`. Read the prompt again with `cat ~/L18b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect how the chart emits its custom definitions. Helm treats the crds directory differently from ordinary templates. Count kinds in a nonempty render. Read helm template --help for flags and check the release list afterward.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **custom resource definitions**. Choose [Extend the Kubernetes API with CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/), then use Ctrl+F for `CustomResourceDefinition`. Confirm the Helm version and inspect the supplied chart values.

[helm template](https://helm.sh/docs/helm/helm_template/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L18b.answer`

```plain
crds.install=false
```{{copy}}

```bash
helm show values argo/argo-cd --version 10.20.12 | grep -A6 '^crds:'
helm template cd argo/argo-cd -n argocd --version 10.20.12 \
  --set crds.install=false > /tmp/cd.yaml
grep -n '^kind: CustomResourceDefinition' /tmp/cd.yaml
```{{copy}}

For this version the CRDs come from templates. Check the file is nonempty and the final grep has no matches. Confirm required CRDs are installed before any later installation. A render-only task ends at the file check.

A Helm release can succeed while its controllers remain unavailable. Prove the deliverable the task asks for.

</details>

Terminal help: `startexam help L18b`
