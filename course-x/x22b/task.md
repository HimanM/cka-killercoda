## X22b · Create an HPA or edit one in place

B   A different cluster already has an HPA called storefront targeting web. Keep its memory metric and behavior rules. Change the CPU utilization target to 55 and the upper bound to 10.

The existing autoscaler has a memory target of 70% and two stabilization windows. Preserve them.

Select **Check** after solving. For details run `verifyexam X22b`. Read the prompt again with `cat ~/X22b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The name of the Deployment and the name of the HPA can differ. A second HPA pointing at the same workload can produce competing decisions.

</details>

<details><summary>Solution and commands</summary>

**Answer B   Edit the existing object by its own name**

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

</details>

Terminal help: `startexam help X22b`
