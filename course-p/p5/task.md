## P5 · Patch one container and generate config

Extend the previous production overlay. Set a 200m CPU request for nginx and inject MODE=prod from a generated ConfigMap. Keep other containers and the shared base intact.

Work from ~/cka-mock/05. Render to /tmp/prod.yaml. Set MODE from ConfigMap runtime.

Select **Check** after solving. For details run `verifyexam P5`. Read the prompt again with `cat ~/P5.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Strategic merge uses a container’s name as the list key here. A misspelled name can add an incomplete second container. A JSON patch targeting /containers/0 instead depends on the array order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the resource identity and the patch target. A successful build can match zero objects. Compare the rendered container, selector and replicas, then check immutable fields before applying.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **kustomization**. Choose [Declarative Management of Kubernetes Objects Using Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/), then use Ctrl+F for `patches`.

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

Terminal help: `startexam help P5`
