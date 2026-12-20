## L15a · Find the failing virtual host

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 23   /   The public IP returns a default page instead of the store. Preserve the other Ingress rules.

**Question**

Which HTTP header and URL component identify the virtual route?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L15a.answer`

Select **Check** after solving. For details run `verifyexam L15a`. Read the prompt again with `cat ~/L15a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the class, Host header and path type before editing a backend. A default response means a listener answered. Test the requested path plus an adjacent path to detect an overly broad match.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `pathType`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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
