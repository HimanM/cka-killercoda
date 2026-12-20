## L43a · Pending address or absent controller

Gateway 19   /   An Envoy proxy Service exists with no external IP. Show a local request without installing a load balancer.

Demonstrate proxy access with the correct Host header. Save the successful body from / to ~/response. The local proxy Service can remain Pending externally. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L43a`. Read the prompt again with `cat ~/L43a.txt`. Verify runtime behavior separately.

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
kubectl -n envoy-gateway-system get svc -l gateway.envoyproxy.io/owning-gateway-namespace=cka-gw,gateway.envoyproxy.io/owning-gateway-name=edge
kubectl -n envoy-gateway-system port-forward svc/PROXY_NAME 8080:80
```{{copy}}

Replace PROXY_NAME. In another terminal run

```bash
curl -fsS -H 'Host: app.example.com' http://127.0.0.1:8080/ > ~/response
```{{copy}}

</details>

Terminal help: `startexam help L43a`
