## L46a · Find the proxy that serves this Gateway

Gateway 25   /   Two namespaces have Gateways named edge. Identify only the Envoy frontend for cka-gw.

Write only the Envoy Service name associated with cka-gw/edge to ~/frontend. Ignore the second Gateway in apps. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L46a`. Read the prompt again with `cat ~/L46a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Locate the proxy Service belonging to the intended Gateway. Port-forward that Service and supply the expected Host header. A working local request proves the proxy path while external address provisioning remains separate.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. For exact route fields, use the Gateway API reference and kubectl explain on the installed version.

**Worked solution**

```bash
kubectl -n envoy-gateway-system get svc -l gateway.envoyproxy.io/owning-gateway-namespace=cka-gw,gateway.envoyproxy.io/owning-gateway-name=edge -o jsonpath='{.items[0].metadata.name}' > ~/frontend
```{{copy}}

</details>

Terminal help: `startexam help L46a`
