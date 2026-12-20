## L34a · Find the implementation and register its class

Gateway 01   /   Identify the Gateway kinds and controllers available on the current cluster. Leave it unchanged.

Save the served gateway.networking.k8s.io resource names to ~/resources using kubectl api-resources -o name, and the cka-eg controllerName to ~/controller. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L34a`. Read the prompt again with `cat ~/L34a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate API discovery from controller ownership. Match controllerName to the running implementation, then inspect the class Accepted condition. A stored class alone cannot program a data plane.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `GatewayClass`. For exact route fields, use the Gateway API reference and kubectl explain on the installed version.

**Worked solution**

```bash
kubectl api-resources --api-group=gateway.networking.k8s.io -o name > ~/resources
kubectl get gatewayclass cka-eg -o jsonpath='{.spec.controllerName}' > ~/controller
```{{copy}}

</details>

Terminal help: `startexam help L34a`
