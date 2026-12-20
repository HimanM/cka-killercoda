## L4a · First fix selection, then the socket

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 06   /   Service catalog has an IP but its slices contain no addresses. The intended Pods are Ready and carry app=catalog.

**Question**

Give the required selector in key=value form

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L4a.answer`

Select **Check** after solving. For details run `verifyexam L4a`. Read the prompt again with `cat ~/L4a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L4a.answer`

```plain
app=catalog
```{{copy}}

```bash
alias k=kubectl
k -n shop get svc catalog -o yaml
k -n shop get pods --show-labels
k -n shop edit svc catalog
```{{copy}}

Compare every selector requirement with the Pod labels. Correct the wrong value in spec.selector. Leave unrelated labels and the Service IP alone. Confirm that the new EndpointSlice addresses are the intended Pods.

</details>

Terminal help: `startexam help L4a`
