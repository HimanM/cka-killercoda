## W3 · Generate, edit and check an HPA

In shop, scale web from 2 to 6 replicas at 60% CPU. Set the scale-down stabilization window to 300 seconds. Create the HPA if absent. Repair an existing one if its CPU reading is unknown.

Create HPA web. The initial Deployment has CPU requests. Metrics availability depends on this playground.

Select **Check** after solving. For details run `verifyexam W3`. Read the prompt again with `cat ~/W3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If web already has an HPA, edit its actual name with k -n shop edit hpa web. Preserve other metrics and scaling policies. W13 shows how to repair missing CPU requests and W14 gives a local patch shortcut.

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

If web already has an HPA, edit its actual name with k -n shop edit hpa web. Preserve other metrics and scaling policies. W13 shows how to repair missing CPU requests and W14 gives a local patch shortcut.

</details>

Terminal help: `startexam help W3`
