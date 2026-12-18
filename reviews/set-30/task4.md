## L42b · Missing references and empty backends

Gateway 18   /   The name is now correct but web selects app=wrong. No healthy backend receives the request.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

The backend Pods have app=web. Give the repaired selector in key=value form

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L42b.answer`

Select **Check** after solving. For details run `verifyexam L42b`. Read the prompt again with `cat ~/L42b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L42b.answer`

```plain
app=web
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get pods --show-labels
k -n cka-gw edit svc web
k -n cka-gw get endpointslice -l kubernetes.io/service-name=web -o yaml
```{{copy}}

Set the intended selector to app=web after checking the deployed labels. Confirm ready addresses point to web Pods and the response identifies web. Keep the Service IP and route intact.

A reference can resolve to an existing Service with zero ready endpoints. Inspect the backend inventory separately.

</details>

Terminal help: `startexam help L42b`
