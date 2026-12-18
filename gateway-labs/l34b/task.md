## L34b · Find the implementation and register its class

Gateway 02   /   Envoy Gateway is already installed. Define cka-eg only if the lab needs a new class.

Create GatewayClass cka-eg for the installed Envoy Gateway controller. Verify its current Accepted condition. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L34b`. Read the prompt again with `cat ~/L34b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
vi class.yaml
kubectl apply -f class.yaml
```{{copy}}



```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: GatewayClass
metadata:
  name: cka-eg
spec:
  controllerName: gateway.envoyproxy.io/gatewayclass-controller
```{{copy}}

</details>

Terminal help: `startexam help L34b`
