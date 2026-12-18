## m4 · Timed case 04

Render chart argo/argo-cd version 10.20.12 for release fleet in ops. Save /tmp/fleet.yaml. No CRDs may appear. Leave the release list unchanged.

Inspect /tmp/fleet.yaml. Helm chart access is needed. Helm must be available and have repository access. Record the starting release list for ops. An absent namespace is acceptable for a local template operation.

Select **Check** after solving. For details run `verifyexam m4`. Read the prompt again with `cat ~/m4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If you cannot identify the next check after a few minutes, flag the task. Record the specific command you want to run on return.

</details>

<details><summary>Solution and commands</summary>

**04   Produce a file only**

```bash
helm list -n ops
helm repo add argo https://argoproj.github.io/argo-helm
helm repo update argo
helm template fleet argo/argo-cd --version 10.20.12 \
  -n ops --kube-version 1.37.0 --set crds.install=false \
  > /tmp/fleet.yaml
test -s /tmp/fleet.yaml
grep -c '^kind:' /tmp/fleet.yaml
grep -c '^kind: CustomResourceDefinition' /tmp/fleet.yaml
helm list -n ops
```{{copy}}

The second count should be zero. If the first is also zero, the render failed. An unchanged Helm release list is part of the answer.

</details>

Terminal help: `startexam help m4`
