## L23a · The base image survives an overlay

Repair 43   /   A dev overlay should emit west-web in dev using nginx:1.29. It still emits shop and nginx:1.27.

Adapted lab. Fix ~/west so kubectl kustomize ~/west emits dev/west-web using nginx:1.29. Preserve ~/base.

Select **Check** after solving. For details run `verifyexam L23a`. Read the prompt again with `cat ~/L23a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the rendered names, namespace and images.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the image name in the base with the images entry. Use the image repository as the match and quote the new tag. Render the overlay and check both the namespace and the final image.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `images`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
vi ~/west/kustomization.yaml
kubectl kustomize ~/west
```{{copy}}

Set namespace to dev and newTag to "1.29". Keep the base unchanged.

**Overlay fields · keep resources and the existing prefix**

```yaml
namespace: dev
images:
  - name: nginx
    newTag: "1.29"
```{{copy}}

</details>

Terminal help: `startexam help L23a`
