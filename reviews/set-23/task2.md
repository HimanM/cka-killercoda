## L19b · Drain blocked and high priority waiting

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 35   /   A high-priority Pod remains Pending. All matching workers are tainted and preemption is Never.

**Question**

Which Pod array permits matching taints? Does priority replace it? Give the field then yes/no

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L19b.answer`

Select **Check** after solving. For details run `verifyexam L19b`. Read the prompt again with `cat ~/L19b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare key, value and effect with the taint on an otherwise eligible node. A toleration removes one exclusion but does not select the host or supply resources. Check the next scheduling event.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **taints tolerations**. Choose [Taints and Tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), then use Ctrl+F for `NoSchedule`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L19b.answer`

```plain
tolerations no
```{{copy}}

```bash
alias k=kubectl
k -n shop describe pod urgent
k get priorityclass urgent -o yaml
k describe node w2
```{{copy}}

Priority changes queue order. Never forbids evicting lower-priority Pods. Even permitted preemption cannot remove a taint. Resolve the actual constraint with an authorized toleration or approved alternative placement, then inspect Scheduled and Ready.

A drain refusal protects running workloads. Force does not provide a spare replica or a valid PDB allowance.

</details>

Terminal help: `startexam help L19b`
