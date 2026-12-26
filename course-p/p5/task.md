Configure the Kustomize overlay at `~/cka-mock/05/overlays/prod` without modifying `base`:
- Keep `4` replicas of Deployment `web` in namespace `prod` using image `nginx:1.28`.
- Set a `200m` CPU request on container `nginx` without disturbing any other containers.
- Generate ConfigMap `runtime` with literal `MODE=prod` and inject it into container `nginx`.
- Save the rendered manifest to `/tmp/prod.yaml`.

Work from `~/cka-mock/05` and build `overlays/prod`.

Select **Check** when finished.

<details><summary>Tip</summary>

Strategic merge uses a container’s name as the list key here. A misspelled name can add an incomplete second container. A JSON patch targeting /containers/0 instead depends on the array order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Use the logical name in envFrom. A generator appends a content hash and rewrites known references. Match both names in the rendered output and verify that MODE is present in the ConfigMap.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `configMapGenerator`.

[kubectl kustomize](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cd ~/cka-mock/05
```{{copy}}

**Add these keys to the overlay**

**overlay additions**

```yaml
configMapGenerator:
  - name: runtime
    literals:
      - MODE=prod
patches:
  - path: web-patch.yaml
```{{copy}}

**overlays/prod/web-patch.yaml**

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: shop
spec:
  template:
    spec:
      containers:
        - name: nginx
          resources:
            requests:
              cpu: 200m
          envFrom:
            - configMapRef:
                name: runtime
```{{copy}}

**Read the effective object**

```bash
kubectl kustomize overlays/prod > /tmp/prod.yaml
grep -E 'runtime-|cpu:|image:|replicas:|namespace:' /tmp/prod.yaml
kubectl apply --dry-run=server -k overlays/prod
```{{copy}}

The patch uses the original resource identity and the container name. The output contains a hashed ConfigMap name and a matching reference in the Pod template. A change in the generated name can therefore trigger a rollout.

Strategic merge uses a container’s name as the list key here. A misspelled name can add an incomplete second container. A JSON patch targeting /containers/0 instead depends on the array order.

</details>

Terminal help: startexam help P5
