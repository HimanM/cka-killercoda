In namespace `shop`, HorizontalPodAutoscaler `web` cannot compute CPU utilization because sidecar container `proxy` in Deployment `web` has no CPU request. Set a `50m` CPU request on container `proxy` while preserving container `app` (`100m`) and HorizontalPodAutoscaler `web`.

This lab verifies container resource requests directly, even on hosts without Metrics Server.

Select **Check** when finished.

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

Terminal help: startexam help L12a
