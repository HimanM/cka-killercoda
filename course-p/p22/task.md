## P22 · A patch succeeds without matching anything

In ~/cka-mock/05/overlays/miss the production overlay should set a 256Mi memory limit on nginx. Its CPU request must stay at 200m. The build and server dry run both succeed. Find the missing limit without editing the base.

Use ~/cka-mock/05. Repair overlays/miss. Preserve the existing ConfigMap reference, replicas and image. Save the corrected render in /tmp/after.yaml.

Select **Check** after solving. For details run `verifyexam P22`. Read the prompt again with `cat ~/P22.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the target name and compare it with the base Deployment.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A successful build can match zero objects. Match the original Deployment name, group and version. Compare the nginx resources before and after the repair. The CPU request proves that the earlier patch still ran.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `patches`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/05
kubectl kustomize overlays/miss > /tmp/before.yaml
vi overlays/miss/kustomization.yaml
kubectl kustomize overlays/miss > /tmp/after.yaml
diff -u /tmp/before.yaml /tmp/after.yaml
kubectl apply --dry-run=server -k overlays/miss
```{{copy}}

Change target.name from typo to web. The rendered nginx resources must include a 256Mi limit and the existing 200m request.

**Second patches entry · keep the existing patch body**

```yaml
target:
  group: apps
  version: v1
  kind: Deployment
  name: web
```{{copy}}

The first patch creates the requests map. The second tests that container 0 is nginx before adding limits. If the test fails, inspect the actual list order before changing the index.

</details>

Terminal help: `startexam help P22`
