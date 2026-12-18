## L15a · Find the failing virtual host

Repair 23   /   The public IP returns a default page instead of the store. Preserve the other Ingress rules.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which HTTP header and URL component identify the virtual route?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L15a.answer`

Select **Check** after solving. For details run `verifyexam L15a`. Read the prompt again with `cat ~/L15a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L15a.answer`

```plain
Host path
```{{copy}}

```bash
alias k=kubectl
k -n shop describe ingress store
k get ingressclass
curl -i -H 'Host: shop.test' http://192.0.2.10/cart
```{{copy}}

Inspect the selected class and controller address. Match the host, path type and Service port. A wrong Host header can select a default rule. Correct only the mistaken rule, then check both the cart path and a sibling path.

</details>

Terminal help: `startexam help L15a`
