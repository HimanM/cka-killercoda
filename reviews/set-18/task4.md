## L5b · Namespace failure or DNS outage

Repair 09   /   Every namespace times out. kube-dns exists, yet its EndpointSlices have no ready servers.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which Deployment and namespace normally supply those ready DNS endpoints?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L5b.answer`

Select **Check** after solving. For details run `verifyexam L5b`. Read the prompt again with `cat ~/L5b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L5b.answer`

```plain
coredns kube-system
```{{copy}}

```bash
alias k=kubectl
k -n kube-system get pods -l k8s-app=kube-dns -o wide
k -n kube-system get endpointslice -l kubernetes.io/service-name=kube-dns
k -n kube-system logs deploy/coredns --previous --tail=40
```{{copy}}

If Pods are Pending, inspect placement and CNI events. For repeated exits, use the failing Pod’s previous logs. A loop message requires the upstream repair in J11. Verify ready addresses, an internal lookup and a known external lookup independently.

A Service object can survive a complete loss of the Pods behind it. Inspect the addresses.

</details>

Terminal help: `startexam help L5b`
