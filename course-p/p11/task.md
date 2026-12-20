## P11 · Patch by name or by position

In the production overlay, set the nginx container memory limit to 256Mi. The base might gain a sidecar later. Compare a named strategic merge patch with a positional JSON patch that verifies the selected item.

Use ~/cka-mock/05. Update overlays/prod only. Keep the CPU request, generated MODE, four replicas and image. Render to /tmp/final.yaml.

Select **Check** after solving. For details run `verifyexam P11`. Read the prompt again with `cat ~/P11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Merge resources under the existing nginx container.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Merge by container name so a sidecar cannot move the target. A positional JSON patch should test the name before changing the array item. Confirm the limit and the existing CPU request under the same container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `patches`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/05
vi overlays/prod/web-patch.yaml
kubectl kustomize overlays/prod > /tmp/final.yaml
kubectl apply --dry-run=server -f /tmp/final.yaml
```{{copy}}

Keep the environment import. The resources block under nginx should read

```yaml
resources:
  requests:
    cpu: 200m
  limits:
    memory: 256Mi
```{{copy}}

</details>

Terminal help: `startexam help P11`
