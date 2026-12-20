## X3b · Find the busiest workload accurately

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   A worker shows 20% CPU in top, yet the scheduler rejects a new Pod requesting 900m. Allocatable CPU is 4 cores and existing requests total 3300m. Explain the rejection.

**Question**

Give unused requested capacity then the deficit, in millicores with units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X3b.answer`

Select **Check** after solving. For details run `verifyexam X3b`. Read the prompt again with `cat ~/X3b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

With top pod -A the first field is the namespace and the second is the Pod. Save both only when requested.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare total requests with allocatable capacity after reservations and existing workloads. The scheduler uses requested resources even when current usage is low. Multiply the per-replica figure before deciding the workload fits.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource management containers**. Choose [Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), then use Ctrl+F for `requests`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X3b.answer`

```plain
700m 200m
```{{copy}}

**Answer B   Read the reservation ledger**

```bash
alias k=kubectl
k top node w2
k describe node w2 | sed -n '/Allocated resources:/,/Events:/p'
k -n shop describe pod queue-0
```{{copy}}

Only 700m is unrequested. A 900m request exceeds the remaining amount by 200m. Measured utilization does not override reserved CPU. Choose an eligible node with capacity or resize according to the workload requirement.

Output · Which question it answers  

top pod --containers · Which running container is consuming resources now?  

describe node · How much schedulable capacity is already requested?  

describe pod · Which scheduling constraint actually failed?  

With top pod -A the first field is the namespace and the second is the Pod. Save both only when requested.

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

Terminal help: `startexam help X3b`
