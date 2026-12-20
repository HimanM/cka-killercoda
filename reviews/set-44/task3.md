## W15 · Scale to zero from a queue metric

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

At idle, a worker should consume no replicas. At least one signal must remain measurable when there are no Pods. Use the existing queue-worker Deployment in shop and an adapter exposing queue_messages_ready.

**Question**

Choose External for a metric outside Kubernetes. Give the metric name and minimum replica count

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W15.answer`

Select **Check** after solving. For details run `verifyexam W15`. Read the prompt again with `cat ~/W15.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Do not simulate idleness with a manual scale to zero. That can pause autoscaling. Use real metric changes and watch the controller’s conditions.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Distinguish the metric source from the scaler. An external queue needs an adapter. A zero minimum also requires support for scale-to-zero. Validate admission and check metric availability separately.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `external`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/W15.answer`

```plain
queue_messages_ready 0
```{{copy}}

**queue-hpa.yaml**

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: queue-worker
  namespace: shop
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: queue-worker
  minReplicas: 0
  maxReplicas: 10
  metrics:
    - type: External
      external:
        metric:
          name: queue_messages_ready
        target:
          type: Value
          value: "30"
```{{copy}}

**01   Check admission and the actual signal**

```bash
alias k=kubectl
k apply --dry-run=server -f queue-hpa.yaml
k get apiservice | grep metrics
k get --raw /apis/external.metrics.k8s.io/v1beta1
k -n shop get deploy queue-worker
```{{copy}}

In v1.37 HPAScaleToZero is beta and enabled by default. Check both API server and controller manager. A zero minimum needs an Object or External metric. Resource-only CPU and memory cannot supply the wake-up signal. This target uses a total Value. A per-worker backlog would require a different target design.

**02   Prove the transition**

```bash
alias k=kubectl
k apply -f queue-hpa.yaml
k -n shop describe hpa queue-worker
k -n shop get deploy queue-worker -w
```{{copy}}

Wait through downscale stabilization with a measured zero, inspect ScaledToZero and add work through the lab queue. Verify replicas return. An unavailable metric is different from a valid zero reading.

Do not simulate idleness with a manual scale to zero. That can pause autoscaling. Use real metric changes and watch the controller’s conditions.

</details>

Terminal help: `startexam help W15`
