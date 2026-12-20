## L1a · Why the new replicas cannot fit

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 01   /   Three copies need 900m each. A worker has 3900m allocatable and 1800m requested by other workloads. The dashboard shows 40% idle CPU. Can all three fit?

**Question**

Give remaining CPU and the equal per-replica maximum in millicores with units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L1a.answer`

Select **Check** after solving. For details run `verifyexam L1a`. Read the prompt again with `cat ~/L1a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare total requests with allocatable capacity after reservations and existing workloads. The scheduler uses requested resources even when current usage is low. Multiply the per-replica figure before deciding the workload fits.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `requests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L1a.answer`

```plain
2100m 700m
```{{copy}}

```bash
alias k=kubectl
k describe node w2
k -n shop describe pod web-3
```{{copy}}

The scheduler has 2100m left for requests. Three copies need 2700m. Check each eligible worker and any sidecars. If explicitly asked to divide this budget equally, the ceiling is 700m each before headroom. Confirm new Pods receive nodes.

</details>

Terminal help: `startexam help L1a`
