## X1a · A worker stops accepting Pods

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   Worker w2 is Ready but shows SchedulingDisabled after completed maintenance. Verify the host can safely return to service and allow new Pods to schedule.

**Question**

Give the kubectl command that restores schedulability once maintenance is confirmed complete

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X1a.answer`

Select **Check** after solving. For details run `verifyexam X1a`. Read the prompt again with `cat ~/X1a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Ready is a health condition. Unschedulable is a placement decision. A stale lease is evidence of missing heartbeats. Keep those observations separate.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare two Lease renewal times and the node conditions. A stale heartbeat and a SchedulingDisabled flag have different causes. After repair verify fresh renewal and whether a new Pod can be assigned.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **leases**. Choose [Leases](https://kubernetes.io/docs/concepts/architecture/leases/), then use Ctrl+F for `Node heartbeats`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X1a.answer`

```plain
kubectl uncordon w2
```{{copy}}

**Answer A   Cordon state**

```bash
alias k=kubectl
k get node w2
k describe node w2
k get pods -A -o wide --field-selector spec.nodeName=w2
k uncordon w2
k get node w2 -o jsonpath='{.spec.unschedulable}{"\n"}'
```{{copy}}

Check that maintenance is complete, Ready is true and the node has no unexpected pressure. An absent or false unschedulable field permits scheduling. An unrelated taint may still exclude some workloads.

</details>

Terminal help: `startexam help X1a`
