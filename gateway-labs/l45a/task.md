## L45a · Wrong identity and stale observations

Gateway 23   /   An unused class points to example.com/wrong. The task authorizes a new Envoy class. Keep existing traffic intact.

Create a new GatewayClass cka-eg for the installed controller. Preserve the unused wrong class. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L45a`. Read the prompt again with `cat ~/L45a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate API discovery from controller ownership. Match controllerName to the running implementation, then inspect the class Accepted condition. A stored class alone cannot program a data plane.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `GatewayClass`. Check the installed version with kubectl explain.

[GatewayClass](https://gateway-api.sigs.k8s.io/reference/api-types/gatewayclass/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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

Terminal help: `startexam help L45a`
