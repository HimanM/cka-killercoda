## L39a · Repair the parent and terminate TLS

Gateway 11   /   The route names listener web but Gateway edge exposes only http. Preserve the backend.

Repair only the parent section of cka-gw/shop to attach to edge/http. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L39a`. Read the prompt again with `cat ~/L39a.txt`. Verify runtime behavior separately.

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
  - backendRefs:
    - name: web
      port: 80
```{{copy}}

</details>

Terminal help: `startexam help L39a`
