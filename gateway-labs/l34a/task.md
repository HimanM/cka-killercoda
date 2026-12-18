## L34a · Find the implementation and register its class

Gateway 01   /   Identify the Gateway kinds and controllers available on the current cluster. Leave it unchanged.

Save the served gateway.networking.k8s.io resource names to ~/resources using kubectl api-resources -o name, and the cka-eg controllerName to ~/controller. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L34a`. Read the prompt again with `cat ~/L34a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl api-resources --api-group=gateway.networking.k8s.io -o name > ~/resources
kubectl get gatewayclass cka-eg -o jsonpath='{.spec.controllerName}' > ~/controller
```{{copy}}

</details>

Terminal help: `startexam help L34a`
