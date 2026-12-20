## L1b · Why the new replicas cannot fit

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 02   /   Three old replicas occupy all three slots. An update permits one extra Pod and zero unavailable. Finish while keeping two healthy replicas.

**Question**

Give integer maxSurge then maxUnavailable

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L1b.answer`

Select **Check** after solving. For details run `verifyexam L1b`. Read the prompt again with `cat ~/L1b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare current capacity with maximum surge and allowed unavailability. A quota can block an extra Pod. Confirm the rollout reaches the updated count while respecting the minimum available replicas.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `maxSurge`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L1b.answer`

```plain
0 1
```{{copy}}

```bash
alias k=kubectl
k -n shop describe deploy web
k -n shop edit deploy web
k -n shop rollout status deploy/web --timeout=90s
```{{copy}}

Set maxSurge to 0 and maxUnavailable to 1 under spec.strategy.rollingUpdate. One old Pod can then release its slot. Wait for actual termination and check readiness before expecting the next replacement. Preserve stricter availability requirements by adding capacity instead.

Check individual nodes. Two separate 400m gaps cannot hold one Pod requesting 700m.

</details>

Terminal help: `startexam help L1b`
