## L19a · Drain blocked and high priority waiting

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 27   /   A drain reports a disruption budget violation. Two of three desired replicas are Ready and minAvailable is two.

**Question**

How many disruptions are allowed and how many Ready replicas allow one eviction?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L19a.answer`

Select **Check** after solving. For details run `verifyexam L19a`. Read the prompt again with `cat ~/L19a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the PDB selector with currently Ready replicas. A zero disruptionsAllowed value means a voluntary eviction would violate the current budget. Restore capacity and recheck before draining.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod disruption budget**. Choose [Specifying a Disruption Budget for your Application](https://kubernetes.io/docs/tasks/run-application/configure-pdb/), then use Ctrl+F for `minAvailable`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L19a.answer`

```plain
0 3
```{{copy}}

```bash
alias k=kubectl
k -n shop get pdb
k -n shop describe pdb web
k -n shop get pods -o wide
```{{copy}}

Two healthy minus two required leaves zero voluntary disruptions. Recover the third replica on an eligible node and check ALLOWED DISRUPTIONS. Retry the authorized drain when the budget permits. Restore scheduling after maintenance.

</details>

Terminal help: `startexam help L19a`
