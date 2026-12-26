In namespace `shop`, prepare manifests for a two-replica Deployment named `api` (image `nginx:1.27`, port `80`), a Service named `front-api` exposing `api` on port `80`, and a HorizontalPodAutoscaler targeting `api` at `65%` CPU utilization with `2` to `8` replicas. Save the manifests without creating the Service or HorizontalPodAutoscaler in the cluster.

Save the manifests in your home directory as `~/api.yaml`, `~/svc.yaml`, and `~/cpu.yaml`. Keep Deployment `api` running with `2` replicas.

Select **Check** when finished.

<details><summary>Tip</summary>

The shell truncates the output file before the command runs. Redirect into a new file, especially when using -f. A failed command can leave an empty draft.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Generate a minimal object locally and check the namespace, API version and nesting. A server dry run adds schema and admission checks. Inspect the result before removing the dry-run flag.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `dry-run`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Build a template without a round trip for each edit**

```bash
alias k=kubectl
k -n shop create deploy api --image=nginx:1.27 --replicas=2 \
  --port=80 --dry-run=client -o yaml |
  k set resources --local -f - --requests=cpu=100m,memory=64Mi \
  -o yaml > api.yaml
k apply --dry-run=server -f api.yaml && k apply -f api.yaml
```{{copy}}

The local command reads one generated Deployment from standard input. Confirm the namespace, container names and requests in api.yaml. Use the next commands only after api exists.

**Reuse the live selector and target reference**

```bash
alias k=kubectl
k -n shop expose deploy api --port=80 --target-port=80 \
  --name=front-api --dry-run=client -o yaml > svc.yaml
k -n shop autoscale deploy api --min=2 --max=8 --cpu=65% \
  --dry-run=client -o yaml > cpu.yaml
k apply --dry-run=server -f svc.yaml -f cpu.yaml
k -n shop get svc/front-api hpa/api --ignore-not-found
```{{copy}}

On a clean lab the final command prints no objects. Files are the deliverable. Submit only the requested paths. A server dry run checks the current API and admission. It cannot show whether the selected Pods actually accept traffic.

**Choose your editing surface**

Task wording · Fastest suitable action  

Save without applying · Generate with -o yaml and redirect to the exact path. Remove status from the draft.  

Change a live field · Use k set or k patch for a known change. Use k edit for nested fields you want to inspect first.  

Install several resources · Render the input once, inspect names and namespaces, then use a server dry run before applying.  

The shell truncates the output file before the command runs. Redirect into a new file, especially when using -f. A failed command can leave an empty draft.

**Read object identity before editing a draft**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
  namespace: shop
spec:
  containers:
    - name: web
      image: nginx:1.27
```

</details>

Terminal help: startexam help F5
