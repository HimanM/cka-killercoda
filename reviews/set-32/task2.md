## L47b · Distinguish two port failures

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 28   /   Port forwarding through the proxy works. The public address still times out.

**Question**

Which path remains unverified, internal or external?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L47b.answer`

Select **Check** after solving. For details run `verifyexam L47b`. Read the prompt again with `cat ~/L47b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Locate the proxy Service belonging to the intended Gateway. Port-forward that Service and supply the expected Host header. A working local request proves the proxy path while external address provisioning remains separate.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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
