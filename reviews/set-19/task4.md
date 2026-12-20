## L8b · Static files and a silent scheduler

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 14   /   Three new Pods have empty nodeName fields. There are no scheduler events. Existing Pods still serve traffic.

**Question**

Give the component to inspect and its default static manifest filename

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L8b.answer`

Select **Check** after solving. For details run `verifyexam L8b`. Read the prompt again with `cat ~/L8b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare desired replicas with actual Pods. No new Pods suggests a controller problem. Existing unbound Pods point toward scheduling. Verify a fresh scheduling decision after restoring the responsible component.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `Control Plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L8b.answer`

```plain
kube-scheduler kube-scheduler.yaml
```{{copy}}

```bash
alias k=kubectl
k -n kube-system get lease kube-scheduler -o yaml
k -n kube-system get pods -l component=kube-scheduler
k -n shop get pod index -o yaml
```{{copy}}

Check schedulerName, gates and lease age. For a failed default scheduler, inspect the exited container on the control plane and correct the reported flag or kubeconfig path. A renewed lease followed by new binding events confirms progress.

A FailedScheduling event about insufficient CPU is positive evidence that a scheduler evaluated that Pod.

</details>

Terminal help: `startexam help L8b`
