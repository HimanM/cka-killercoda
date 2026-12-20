## P22 · A patch succeeds without matching anything

In kustomize/overlays/miss the production overlay should set a 256Mi memory limit on nginx. Its CPU request must stay at 200m. The build and server dry run both succeed. Find the missing limit without editing the base.

Use ~/cka-mock/05. Repair overlays/miss. Preserve the existing ConfigMap reference, replicas and image. Save the corrected render in /tmp/after.yaml.

Select **Check** after solving. For details run `verifyexam P22`. Read the prompt again with `cat ~/P22.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the target name and compare it with the base Deployment.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the resource identity and the patch target. A successful build can match zero objects. Compare the rendered container, selector and replicas, then check immutable fields before applying.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `patches`.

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

</details>

Terminal help: `startexam help P22`
