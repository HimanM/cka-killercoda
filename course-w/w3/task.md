Create a `HorizontalPodAutoscaler` named `web` in namespace `shop` targeting Deployment `web`:
- Set `minReplicas` to `2` and `maxReplicas` to `6`.
- Target an average CPU utilization of `60%`.
- Set the scale-down `stabilizationWindowSeconds` to `300`.

Deployment `web` in namespace `shop` already defines CPU requests. Live metrics availability depends on whether Metrics Server is installed in the cluster.

Select **Check** when finished.

<details><summary>Tip</summary>

If `web` already has an HPA, edit it in place with `kubectl -n shop edit hpa web` to preserve other metrics and scaling policies. Ensure every container in the target Deployment defines CPU requests so utilization can be calculated.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the scale target and resource requests with the metric. CPU utilization requires a request denominator. A valid HPA manifest can still show unknown metrics when requests or the metrics service are absent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `utilization`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**New HPA  /  generate the long part**

```bash
alias k=kubectl
k -n shop get deploy web
k -n shop get hpa
k -n shop autoscale deploy web --min=2 --max=6 --cpu=60% \
  --dry-run=client -o yaml > scale.yaml
vi scale.yaml
```{{copy}}

Insert behavior under spec, level with metrics. Remove the generated status section. The complete result, reordered for reading, is below. The command looks up the Deployment even during a client dry run.

**scale.yaml**

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: web
  namespace: shop
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: web
  minReplicas: 2
  maxReplicas: 6
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 60
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 300
```{{copy}}

```bash
alias k=kubectl
k apply --dry-run=server -f scale.yaml && k apply -f scale.yaml
k -n shop describe hpa web
```{{copy}}

If `web` already has an HPA, edit it in place with `kubectl -n shop edit hpa web` and preserve any other metrics and scaling policies. Ensure every container in the target Deployment defines CPU requests.

</details>

Terminal help: startexam help W3
