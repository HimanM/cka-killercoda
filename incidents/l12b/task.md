Update `~/queue.yaml` for Deployment `queue` in namespace `shop` to use an `External` metric named `queue_depth` and pass server dry-run validation. Set `minReplicas` to `1` since `HPAScaleToZero` is not enabled on this cluster.

No external metrics adapter is installed; validate `~/queue.yaml` with server dry-run.

Select **Check** when finished.

<details><summary>Tip</summary>

A CPU-only HPA cannot wake from zero.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Distinguish the metric source from the scaler. An external queue needs an adapter. A zero minimum also requires support for scale-to-zero. Validate admission and check metric availability separately.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `external`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
vi ~/queue.yaml
kubectl create --dry-run=server -f ~/queue.yaml
```{{copy}}

For this cluster use minReplicas 1 and replace metrics with

```yaml
metrics:
- type: External
  external:
    metric:
      name: queue_depth
    target:
      type: AverageValue
      averageValue: '1'
```{{copy}}

</details>

Terminal help: startexam help L12b
