## L33b · The listener and its backend disagree

Network 17   /   The same route now attaches, but ResolvedRefs is false with RefNotPermitted. It targets a Service in data.

Add a ReferenceGrant in the backend namespace. Authorize only the source namespace’s HTTPRoutes to access the single target Service. Keep route and parent unchanged. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L33b`. Read the prompt again with `cat ~/L33b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
vi grant.yaml
kubectl apply -f grant.yaml
```{{copy}}



```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: ReferenceGrant
metadata:
  name: allow
  namespace: data
spec:
  from:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    namespace: shop
  to:
  - group: ''
    kind: Service
    name: orders
```{{copy}}

</details>

Terminal help: `startexam help L33b`
