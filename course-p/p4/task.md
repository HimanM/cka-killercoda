## P4 · Build a Kustomize overlay

Keep the shared base unchanged. Render a production variant of F2 with four replicas, namespace prod and image nginx:1.28. Save the complete rendered manifest to /tmp/prod.yaml.

Work from ~/cka-mock/05. The base has been prepared.

Select **Check** after solving. For details run `verifyexam P4`. Read the prompt again with `cat ~/P4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

kubectl kustomize prints output. kubectl apply -k overlays/prod changes live state. Use -f for a rendered object file. When a task asks for the rendered result, a kustomization.yaml by itself is incomplete.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Render from the overlay directory and inspect final namespace, names and image. A valid base can still be referenced from the wrong relative path. Compare the base afterward to ensure it remains reusable.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `Bases and Overlays`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/05
```{{copy}}

**Build the tree**

The base is already supplied. Keep both base files unchanged. Create overlays/prod/kustomization.yaml. Resource paths are resolved relative to the kustomization file that lists them.



```bash
mkdir -p overlays/prod
```{{copy}}

**overlays/prod/kustomization.yaml**

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
namespace: prod
resources:
  - ../../base
replicas:
  - name: web
    count: 4
images:
  - name: nginx
    newTag: "1.28"
```{{copy}}

**Prove what changed**

```bash
kubectl kustomize base > /tmp/base.yaml
kubectl kustomize overlays/prod > /tmp/prod.yaml
diff -u /tmp/base.yaml /tmp/prod.yaml
kubectl apply --dry-run=server -f /tmp/prod.yaml
```{{copy}}

The namespace transformer changes shop to prod. The image transformer matches the image name. The replicas transformer matches the workload name. Confirm the selector still matches the Pod template.

kubectl kustomize prints output. kubectl apply -k overlays/prod changes live state. Use -f for a rendered object file. When a task asks for the rendered result, a kustomization.yaml by itself is incomplete.

</details>

Terminal help: `startexam help P4`
