## L39b · Repair the parent and terminate TLS

Gateway 12   /   Add HTTPS for app.example.com with the supplied files. Use Secret edge-tls in the Gateway namespace.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give listener TLS mode and certificate Secret name

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L39b.answer`

Select **Check** after solving. For details run `verifyexam L39b`. Read the prompt again with `cat ~/L39b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L39b.answer`

```plain
Terminate edge-tls
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw create secret tls edge-tls --cert=tls.crt --key=tls.key
k -n cka-gw edit gateway edge
k -n cka-gw edit httproute web-route
```{{copy}}

Add the G5 listener and reference the exact section name https. Confirm the TLS listener resolved its Secret. Test with the trusted CA and curl --resolve as in G5. Keep any other required listeners.

Changing only the listener protocol leaves the route attached to its previous named section. Inspect both objects.

</details>

Terminal help: `startexam help L39b`
