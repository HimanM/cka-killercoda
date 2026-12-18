## L42a · Missing references and empty backends

Gateway 17   /   The route names web-typo. Resolve BackendNotFound without creating another Service.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the corrected backend name

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L42a.answer`

Select **Check** after solving. For details run `verifyexam L42a`. Read the prompt again with `cat ~/L42a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L42a.answer`

```plain
web
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get svc
k -n cka-gw edit httproute web-route
k -n cka-gw describe httproute web-route
```{{copy}}

Correct the intended backendRef name to web and compare its port with the Service. Confirm the current generation resolves its references. Test / with app.example.com.

</details>

Terminal help: `startexam help L42a`
