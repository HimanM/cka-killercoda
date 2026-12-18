## L36b · An exact path and a beta header

Gateway 06   /   Start again from G2. Only requests with X-Version set to beta should reach canary.

Edit cka-gw/shop. Route only X-Version: beta to canary. Keep web as fallback. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L36b`. Read the prompt again with `cat ~/L36b.txt`. Verify runtime behavior separately.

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
    - headers:
      - name: X-Version
        value: beta
    backendRefs:
    - name: canary
      port: 80
  - backendRefs:
    - name: web
      port: 80
```{{copy}}

</details>

Terminal help: `startexam help L36b`
