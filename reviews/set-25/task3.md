## L27a · Which Service field changed?

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 06   /   The rollout succeeded. The Service selector includes track=old while the current Pod template has track=stable.

**Question**

Give the updated selector key=value

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L27a.answer`

Select **Check** after solving. For details run `verifyexam L27a`. Read the prompt again with `cat ~/L27a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L27a.answer`

```plain
track=stable
```{{copy}}

```bash
alias k=kubectl
k -n shop get svc front -o yaml
k -n shop get pods -l app=web --show-labels
k -n shop get endpointslice -l kubernetes.io/service-name=front
```{{copy}}

Check that stable is the approved target. Change the track value in the Service selector. Preserve app=web and the published port. Verify only the intended addresses become ready. A broad selector may send real traffic to a canary.

</details>

Terminal help: `startexam help L27a`
