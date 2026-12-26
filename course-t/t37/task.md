Deployment `analytics` in namespace `mem-lab` has `2` replicas stuck `Pending`. Measured workload memory usage is under `50Mi`.

- Resolve the scheduling failure so both replicas run `Ready`.
- Set container memory requests to at most `256Mi`.
- Preserve `2` replicas and container image `nginx:1.27`.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect Pod events with kubectl describe to see why the scheduler cannot place analytics.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Scheduler Insufficient memory events compare Pod container requests against node allocatable capacity rather than live usage, so sizing requests realistically resolves scheduling blocks without altering node capacity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management pods containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `requests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect the scheduling failure and current resource requests**

```bash
kubectl -n mem-lab get pods
kubectl -n mem-lab describe pods -l app=analytics
kubectl -n mem-lab get deploy analytics -o yaml
```{{copy}}

Events show `Insufficient memory` because the container requests `64Gi`.

**Target container resource request**

```yaml
resources:
  requests:
    cpu: 50m
    memory: 128Mi
```{{copy}}

**02   Reduce memory request and verify rollout**

```bash
kubectl -n mem-lab set resources deploy/analytics --requests=cpu=50m,memory=128Mi
kubectl -n mem-lab rollout status deploy/analytics
kubectl -n mem-lab get pods
```{{copy}}

</details>

Terminal help: startexam help T37
