## L12a · Unknown targets and an idle queue

Repair 18   /   The HPA target is unknown even though top shows CPU use. A sidecar was added in the latest deployment.

Set a 50m CPU request on the proxy sidecar of shop/web. Preserve the app request and the CPU HPA. This exercise checks requests, even on a host without Metrics Server.

Select **Check** after solving. For details run `verifyexam L12a`. Read the prompt again with `cat ~/L12a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect requests on every container.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the scale target and resource requests with the metric. CPU utilization requires a request denominator. A valid HPA manifest can still show unknown metrics when requests or the metrics service are absent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `utilization`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop set resources deploy/web -c proxy --requests=cpu=50m
```{{copy}}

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

Terminal help: `startexam help L12a`
