## F2 · Build and inspect YAML

Save a two-replica Deployment named web in shop as web.yaml. Use nginx:1.27 and expose container port 80. Validate the file without creating anything.

Write ~/web.yaml. Do not apply.

Select **Check** after solving. For details run `verifyexam F2`. Read the prompt again with `cat ~/F2.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A dash starts a sequence item. Sibling keys inside that item align with name. Use spaces and keep the literal hyphen. A server dry run checks admission and schema. It cannot verify that a node can pull the image or that a process listens on port 80.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Generate a minimal object locally and check the namespace, API version and nesting. A server dry run adds schema and admission checks. Inspect the result before removing the dry-run flag.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `dry-run`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Generate a starting point**

```bash
kubectl -n shop create deployment web --image=nginx:1.27 \
  --replicas=2 --port=80 --dry-run=client -o yaml > web.yaml
kubectl explain deployment.spec.template.spec.containers.ports
kubectl apply --dry-run=server --validate=strict -f web.yaml
```{{copy}}

This compact equivalent is also the base file for the Kustomize lab. The selector must match the Pod template labels. Labels on the Deployment itself do not put labels on its Pods.

**web.yaml**

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: shop
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
        - name: nginx
          image: nginx:1.27
          ports:
            - containerPort: 80
```{{copy}}

A dash starts a sequence item. Sibling keys inside that item align with name. Use spaces and keep the literal hyphen. A server dry run checks admission and schema. It cannot verify that a node can pull the image or that a process listens on port 80.

</details>

Terminal help: `startexam help F2`
