## L10a · Binding failure or mount failure

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 15   /   Claim reports is Pending. Its class delays binding and a consumer names a node directly.

**Question**

Give the bypassing field then the exact-match scheduling alternative

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L10a.answer`

Select **Check** after solving. For details run `verifyexam L10a`. Read the prompt again with `cat ~/L10a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the volume’s node affinity with the consumer’s placement constraints. Delayed binding needs a schedulable consumer. A forced nodeName bypasses the scheduler that selects the volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `WaitForFirstConsumer`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L10a.answer`

```plain
nodeName nodeSelector
```{{copy}}

```bash
alias k=kubectl
k -n data describe pvc reports
k get sc local-wait -o yaml
k -n data get pod report -o yaml
```{{copy}}

With WaitForFirstConsumer the scheduler coordinates placement and provisioning. Replace nodeName with a matching nodeSelector in the workload template. Recreate a standalone lab Pod only if permitted. Verify the claim binds and the selected node satisfies the volume topology.

</details>

Terminal help: `startexam help L10a`
