## L13a · Missing agents and stalled initialization

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 19   /   A DaemonSet has a lower desired count than expected. One labeled worker has no agent.

**Question**

Give the DaemonSet status field for desired coverage

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L13a.answer`

Select **Check** after solving. For details run `verifyexam L13a`. Read the prompt again with `cat ~/L13a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare eligible nodes with desiredNumberScheduled. A missing toleration can exclude a node before a Pod exists. Fix the template and compare desired, current and ready counts.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **daemonset**. Choose [DaemonSet](https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/), then use Ctrl+F for `taints`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L13a.answer`

```plain
desiredNumberScheduled
```{{copy}}

```bash
alias k=kubectl
k -n ops describe ds node-agent
k get nodes --show-labels
k describe node w2
```{{copy}}

Separate eligibility from readiness. Compare the template selector and required affinity with w2 and inspect its taints. Correct the intended selector or add only an authorized toleration. Desired should reflect eligible nodes. Check the agent on w2 becomes Ready.

</details>

Terminal help: `startexam help L13a`
