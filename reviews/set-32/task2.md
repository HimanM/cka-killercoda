## L47b · Distinguish two port failures

Gateway 28   /   Port forwarding through the proxy works. The public address still times out.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which path remains unverified, internal or external?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L47b.answer`

Select **Check** after solving. For details run `verifyexam L47b`. Read the prompt again with `cat ~/L47b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L47b.answer`

```plain
external
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get gateway edge -o wide
k -n envoy-gateway-system describe svc PROXY
curl -m 4 -i -H 'Host: app.example.com' http://192.0.2.10/
```{{copy}}

Verify the assigned address, listener port, DNS, externalTrafficPolicy, load-balancer health and firewall path. If no provider allocated an address, record that dependency. Use a real outside client for the final test. Keep the working route unchanged.

A local tunnel bypasses the external network. Verify the restored path from the requester’s location.

</details>

Terminal help: `startexam help L47b`
