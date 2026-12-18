## L4b · First fix selection, then the socket

Repair 07   /   Slice addresses now exist. Requests to Service port 80 fail while a direct connection to Pod port 8080 succeeds.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the Service field and numeric target

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L4b.answer`

Select **Check** after solving. For details run `verifyexam L4b`. Read the prompt again with `cat ~/L4b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L4b.answer`

```plain
targetPort 8080
```{{copy}}

```bash
alias k=kubectl
k -n shop get endpointslice -l kubernetes.io/service-name=catalog -o yaml
k -n shop exec client -- wget -T 3 -O- http://10.244.1.9:8080/
k -n shop exec client -- wget -T 3 -O- http://catalog:80/
```{{copy}}

If the slice advertises 8081, correct targetPort to 8080 on catalog. A named target requires the same name on the container port. Check the regenerated slice port, then repeat the original request. Avoid hand-editing controller-owned slices.

Use the same client throughout. A different source namespace can change both DNS search paths and policy.

</details>

Terminal help: `startexam help L4b`
