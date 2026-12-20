## X22a · Create an HPA or edit one in place

A   Scale shop/web from 3 to 10 replicas at 55% CPU. Save the object as /tmp/web-hpa.yaml. Do not change the cluster.

The Deployment is ready to query. Use the exact file location.

Select **Check** after solving. For details run `verifyexam X22a`. Read the prompt again with `cat ~/X22a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The name of the Deployment and the name of the HPA can differ. A second HPA pointing at the same workload can produce competing decisions.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the scale target and resource requests with the metric. CPU utilization requires a request denominator. A valid HPA manifest can still show unknown metrics when requests or the metrics service are absent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `utilization`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Answer A   Generate and stop at the requested file**

```bash
alias k=kubectl
k -n shop get deploy web
k -n shop autoscale deploy web --min=3 --max=10 --cpu=55% \
  --dry-run=client -o yaml > /tmp/web-hpa.yaml
vi /tmp/web-hpa.yaml
k apply --dry-run=server -f /tmp/web-hpa.yaml
```{{copy}}

Remove generated status. Verify the target is Deployment/web, not a ReplicaSet. Look for type Utilization and averageUtilization 55. Leave the file in place without a live apply.

**Read the CPU target as a percentage of requests**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 60
```

</details>

Terminal help: `startexam help X22a`
