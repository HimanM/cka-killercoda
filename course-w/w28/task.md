Repair `~/queue.yaml` and deploy Deployment `queue` in namespace `dispatch`:
- Create namespace `dispatch` if it does not exist.
- Preserve Deployment name `queue`, labels, and container name `web`.
- Set the image to `nginx:1.27`, resource requests to `50m` CPU and `64Mi` memory, and resource limits to `100m` CPU and `128Mi` memory.
- Leave the corrected `~/queue.yaml` file in place and ensure Deployment `queue` is rolled out.

Select **Check** when finished.

<details><summary>Tip</summary>

A manifest can fail at different stages. Recheck the saved file after each fix and inspect the resulting Pod.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Validate the namespace and request limits before debugging image pulls. The server can accept a manifest that names a nonexistent image tag.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management for pods and containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `requests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Check the destination and resource budget**

```bash
kubectl get ns dispatch
kubectl create namespace dispatch
kubectl apply --dry-run=server -f ~/queue.yaml
vi ~/queue.yaml
```{{copy}}

Create the namespace only if absent. The draft asks for more CPU and memory than its own limits. Compare the image spelling with the required version before submitting again.

**Replacement under the web container**

```yaml
image: nginx:1.27
resources:
  requests: {cpu: 50m, memory: 64Mi}
  limits: {cpu: 100m, memory: 128Mi}
```{{copy}}

**02   Validate before committing**

```bash
kubectl apply --dry-run=server -f ~/queue.yaml
kubectl apply -f ~/queue.yaml
kubectl -n dispatch rollout status deploy/queue
kubectl -n dispatch get pods -o wide
```{{copy}}

Wait for an available replica. If a Pod stays in ImagePullBackOff, its events distinguish a bad tag from registry connectivity. The grader checks both the file and the live object.

</details>

Terminal help: startexam help W28
