## L1a · Why the new replicas cannot fit

Repair 01   /   Three copies need 900m each. A worker has 3900m allocatable and 1800m requested by other workloads. The dashboard shows 40% idle CPU. Can all three fit?

Adapted lab. This cluster uses a 2100m namespace CPU quota to model the worker budget. Reduce each of three shop/web requests to the largest equal number of millicores that fits. Keep the quota. Actual scheduling depends on the worker CPU.

Select **Check** after solving. For details run `verifyexam L1a`. Read the prompt again with `cat ~/L1a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Subtract reserved requests, then divide by three.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare total requests with allocatable capacity after reservations and existing workloads. The scheduler uses requested resources even when current usage is low. Multiply the per-replica figure before deciding the workload fits.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `requests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop set resources deploy/web --requests=cpu=700m
```{{copy}}

**Compare requests and limits in the same container**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
resources:
  requests:
    cpu: 200m
    memory: 64Mi
  limits:
    memory: 256Mi
```

</details>

Terminal help: `startexam help L1a`
