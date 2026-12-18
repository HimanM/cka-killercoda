## L16a · Two independent attachment checks

Repair 24   /   Route orders exists but does not attach to a shared Gateway. Its namespace is shop and the Gateway lives in edge.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which listener field governs permission to attach from shop?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L16a.answer`

Select **Check** after solving. For details run `verifyexam L16a`. Read the prompt again with `cat ~/L16a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L16a.answer`

```plain
allowedRoutes
```{{copy}}

```bash
alias k=kubectl
k -n shop get httproute orders -o yaml
k -n edge get gateway edge -o yaml
k get ns shop --show-labels
```{{copy}}

Read status.parents for this specific parent. Include namespace edge on the parentRef. If the listener uses a namespace selector, check the authorized label on shop. Confirm the matching parent reports Accepted=True.

</details>

Terminal help: `startexam help L16a`
