## L1a · Why the new replicas cannot fit

Repair 01   /   Three copies need 900m each. A worker has 3900m allocatable and 1800m requested by other workloads. The dashboard shows 40% idle CPU. Can all three fit?

Adapted lab. This cluster uses a 2100m namespace CPU quota to model the worker budget. Reduce each of three shop/web requests to the largest equal number of millicores that fits. Keep the quota. Actual scheduling depends on the worker CPU.

Select **Check** after solving. For details run `verifyexam L1a`. Read the prompt again with `cat ~/L1a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Subtract reserved requests, then divide by three.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop set resources deploy/web --requests=cpu=700m
```{{copy}}

</details>

Terminal help: `startexam help L1a`
