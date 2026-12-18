## L16b · Two independent attachment checks

Repair 30   /   Attachment is permitted but the route still misses listener secure. The HTTPS listener only serves store.lab.

Repair the hostname of shop/orders so it matches listener secure on edge/edge. Confirm HTTPS using the supplied certificate. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L16b`. Read the prompt again with `cat ~/L16b.txt`. Verify runtime behavior separately.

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
  name: orders
  namespace: shop
spec:
  parentRefs:
  - name: edge
    sectionName: secure
    namespace: edge
  hostnames:
  - store.lab
  rules:
  - backendRefs:
    - name: web
      port: 80
```{{copy}}

</details>

Terminal help: `startexam help L16b`
