## L46a · Find the proxy that serves this Gateway

Gateway 25   /   Two namespaces have Gateways named edge. Identify only the Envoy frontend for cka-gw.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the owning Gateway namespace and name in that order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L46a.answer`

Select **Check** after solving. For details run `verifyexam L46a`. Read the prompt again with `cat ~/L46a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Locate the proxy Service belonging to the intended Gateway. Port-forward that Service and supply the expected Host header. A working local request proves the proxy path while external address provisioning remains separate.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. For exact route fields, use the Gateway API reference and kubectl explain on the installed version.

**Worked solution**

Save this line in `~/L46a.answer`

```plain
cka-gw edge
```{{copy}}

```bash
alias k=kubectl
k get svc -A -l gateway.envoyproxy.io/owning-gateway-name=edge \
  --show-labels
k -n envoy-gateway-system describe svc PROXY
```{{copy}}

Match the owning-gateway-namespace label to cka-gw as well as the name. Confirm selector, published ports and ready proxy Pods. Replace PROXY before running the second command. Other implementations can use different labels.

</details>

Terminal help: `startexam help L46a`
