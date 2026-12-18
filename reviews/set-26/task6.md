## L31b · No outside address and an HTTP error

Network 15   /   The controller returns 404 for one host and 503 for another. Neither reaches the application.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which status suggests route mismatch then which suggests upstream unavailability?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L31b.answer`

Select **Check** after solving. For details run `verifyexam L31b`. Read the prompt again with `cat ~/L31b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L31b.answer`

```plain
404 503
```{{copy}}

```bash
alias k=kubectl
k -n shop describe ingress store
k -n shop get svc api -o yaml
k -n shop get endpointslice -l kubernetes.io/service-name=api -o yaml
```{{copy}}

Compare class, host, path and pathType with the first request. For the other request inspect the controller log, Service port and ready endpoints. Correct the demonstrated fault. Retest with the right host on the controller address and check the upstream log.

Status codes are clues. An application can generate the same code as the edge proxy.

</details>

Terminal help: `startexam help L31b`
