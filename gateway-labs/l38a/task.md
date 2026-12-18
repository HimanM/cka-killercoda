## L38a · Migrate one path without losing the host

Gateway 09   /   Migrate /app from an existing Ingress to edge. Preserve the old route while proving the replacement.

Create cka-gw/shop for /app on edge/http. Keep the old Ingress as migration input. Only Gateway traffic is graded. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L38a`. Read the prompt again with `cat ~/L38a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

```bash
vi repair.yaml
kubectl apply -f repair.yaml
```{{copy}}



```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: shop
  namespace: cka-gw
spec:
  parentRefs:
  - name: edge
    sectionName: http
  hostnames:
  - app.example.com
  rules:
  - matches:
    - path:
        type: PathPrefix
        value: /app
    backendRefs:
    - name: web
      port: 80
```{{copy}}

</details>

Terminal help: `startexam help L38a`
