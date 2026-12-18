## P2 · Argo CD without duplicate CRDs

Existing Argo CD CRDs are managed by another team. Render argo/argo-cd chart 10.20.12 as fleet in ops at /tmp/fleet.yaml. Exclude all CRDs. Do not install the release.

Use the specified chart version. This check inspects the rendered file only.

Select **Check** after solving. For details run `verifyexam P2`. Read the prompt again with `cat ~/P2.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

grep -c prints 0 but returns status 1 when there are no matches. Check the file is nonempty first. A failed render can also yield an empty file and a misleading zero.

</details>

<details><summary>Solution and commands</summary>

**Pin the chart and inspect its values**

```bash
helm repo add argo https://argoproj.github.io/argo-helm
helm repo update argo
helm search repo argo/argo-cd --versions | head
helm show values argo/argo-cd --version "10.20.12" | grep -A5 '^crds:'
```{{copy}}

Helm handles files under a chart’s crds directory separately. A chart may also emit CustomResourceDefinitions from ordinary templates. For this chart version the crds.install value controls those templates.

**Render and test the actual output**

```bash
helm template fleet argo/argo-cd -n ops --version "10.20.12" \
  --kube-version 1.37.0 --set crds.install=false > /tmp/fleet.yaml
test -s /tmp/fleet.yaml
grep -c '^kind:' /tmp/fleet.yaml
grep -c '^kind: CustomResourceDefinition' /tmp/fleet.yaml
kubectl -n ops apply --dry-run=server -f /tmp/fleet.yaml
```{{copy}}

Render in the test lab · Observed result  

--skip-crds alone · Three CRDs remained. Those objects came from templates.  

crds.install=false · Zero CRDs remained. The 55 other resources passed a v1.37.0 API dry run with the ops namespace present.  

**If installation is requested separately**

First check that the required CRDs exist and are compatible. Reuse the same chart version, release name, namespace and values with helm install. Confirm Helm status and controller readiness.

grep -c prints 0 but returns status 1 when there are no matches. Check the file is nonempty first. A failed render can also yield an empty file and a misleading zero.

</details>

Terminal help: `startexam help P2`
