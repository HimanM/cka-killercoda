## W13 · Repair an existing HPA without replacing it

The existing shop/web HPA shows unknown CPU. Its target is 60%. nginx requests no CPU. A sidecar already requests 50m. Assign nginx 200m and explain why the first reading of 175m per Pod can request a third replica.

Edit nginx only and keep observer unchanged.

Select **Check** after solving. For details run `verifyexam W13`. Read the prompt again with `cat ~/W13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

An HPA scales the target. Editing replicas repeatedly fights the controller. On an existing HPA use k -n shop edit hpa web to change the policy in place.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the scale target and resource requests with the metric. CPU utilization requires a request denominator. A valid HPA manifest can still show unknown metrics when requests or the metrics service are absent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `utilization`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Check the pipeline before editing**

```bash
alias k=kubectl
k -n shop describe hpa web
k -n shop top pods --containers
k get apiservice v1beta1.metrics.k8s.io
k -n shop get deploy web -o yaml
```{{copy}}

If all top requests fail, inspect the metrics API and authorization first. A missing CPU request event points at the workload. A missing target means the HPA cannot look up the scale subresource. Each failure needs a different repair.

**Change one container**

```bash
alias k=kubectl
k -n shop set resources deploy/web -c nginx --requests=cpu=200m
k -n shop rollout status deploy/web
k -n shop get hpa web -w
```{{copy}}

Wait for fresh samples and press Ctrl+C. Confirm the sidecar still requests 50m and the desired CPU target is still 60%. Do not replace a multi-metric HPA with a newly generated single-metric one.

**Do the arithmetic**

Input · Result for two fully sampled, ready Pods  

Sum of CPU requests · 200m + 50m = 250m per Pod.  

Average utilization · 175m / 250m = 70%. This calculation uses both containers for a Pod-level Resource metric.  

Raw recommendation · Round 2 × 70 / 60 up to 3. Tolerance, stabilization, missing samples and behavior rules affect the observed result.  

Single-container variant · At 180m usage and a 200m request, utilization is 90%. Two replicas at a 60% target also give 3.  

An HPA scales the target. Editing replicas repeatedly fights the controller. On an existing HPA use k -n shop edit hpa web to change the policy in place.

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

Terminal help: `startexam help W13`
