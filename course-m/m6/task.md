## m6 · Timed case 06

The shop/web Deployment has two replicas and no CPU requests. Set 200m per nginx container. Configure scaling from 2 to 6 at 60% average CPU and delay scale-down with a 300-second stabilization window.

Name the HPA web. Check runtime metrics separately. Wait for both web replicas and check for CPU metrics. Leave the metrics system unchanged.

Select **Check** after solving. For details run `verifyexam m6`. Read the prompt again with `cat ~/m6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If you cannot identify the next check after a few minutes, flag the task. Record the specific command you want to run on return.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Add a CPU request to each measured container before setting the percentage target. Check the live requests and scale-down behavior. Missing metrics may reflect a missing adapter rather than an incorrect HPA.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **horizontal pod autoscaling**. Choose [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), then use Ctrl+F for `utilization`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**06   Configure both the denominator and the policy**

```bash
kubectl -n shop set resources deploy/web -c nginx --requests=cpu=200m
kubectl -n shop rollout status deploy/web
alias k=kubectl
k -n shop autoscale deploy web --min=2 --max=6 --cpu=60% \
  --dry-run=client -o yaml > scale.yaml
vi scale.yaml
```{{copy}}

In the generated file, remove status and add these lines below spec at the same indentation as minReplicas. W3 shows the complete object.

**insert under spec**

```yaml
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 300
```{{copy}}

```bash
alias k=kubectl
k apply --dry-run=server -f scale.yaml && k apply -f scale.yaml
k -n shop describe hpa web
```{{copy}}

Verify Deployment/web, 2–6 replicas, CPU 60%, a 300-second window and a fresh metrics sample.

Keep the percent sign. A bare CPU number selects a quantity. W3 shows the complete file.

</details>

Terminal help: `startexam help m6`
