## L4a · First fix selection, then the socket

Repair 06   /   Service catalog has an IP but its slices contain no addresses. The intended Pods are Ready and carry app=catalog.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the required selector in key=value form

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L4a.answer`

Select **Check** after solving. For details run `verifyexam L4a`. Read the prompt again with `cat ~/L4a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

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
