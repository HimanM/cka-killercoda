In namespace `shop`, update existing HorizontalPodAutoscaler `storefront` targeting Deployment `web`. Keep its memory metric and scaling behavior rules, and change the CPU utilization target to `55%` and maximum replicas to `10`.

In namespace `shop`, preserve the existing `70%` memory target and both stabilization windows on HorizontalPodAutoscaler `storefront`.

Select **Check** when finished.

<details><summary>Tip</summary>

The name of the Deployment and the name of the HPA can differ. A second HPA pointing at the same workload can produce competing decisions.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the existing metrics array before changing scale behavior. Keep every metric and change the requested window only. Validate the autoscaling/v2 render and inspect its target.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `behavior`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Edit the existing object by its own name**

```bash
alias k=kubectl
k -n shop get hpa
k -n shop get hpa storefront -o yaml
k -n shop edit hpa storefront
k -n shop describe hpa storefront
k -n shop top pods --containers
```{{copy}}

Set spec.maxReplicas to 10. In spec.metrics find the resource named cpu and update target.averageUtilization to 55. Confirm the original memory metric and both behavior blocks survived.

**Quick arithmetic**

At four replicas with 82% average CPU, the raw CPU recommendation is the ceiling of 4 × 82 / 55, or six. A competing memory metric can recommend more. Review current metrics and conditions before attributing a delay to broken scaling.

The name of the Deployment and the name of the HPA can differ. A second HPA pointing at the same workload can produce competing decisions.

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

Terminal help: startexam help X22b
