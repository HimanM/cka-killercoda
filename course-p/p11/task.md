Update Kustomize overlay `~/cka-mock/05/overlays/prod` without modifying `base`:
- Keep `4` replicas of Deployment `web` in namespace `prod`, image `nginx:1.28`, the `200m` CPU request on container `nginx`, and the generated `MODE=prod` ConfigMap `runtime` reference.
- Add a `256Mi` memory limit to container `nginx`.
- Render the overlay and save it to `/tmp/final.yaml`.

Work from `~/cka-mock/05` and modify only `overlays/prod`.

Select **Check** when finished.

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

Terminal help: startexam help P11
