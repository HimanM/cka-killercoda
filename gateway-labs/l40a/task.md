## L40a · Redirect the client or rewrite upstream

Gateway 13   /   After HTTPS succeeds, redirect HTTP clients permanently and retain their request path.

Keep HTTPS routing to web. Add a separate route redirect on http for app.example.com, returning 301 to HTTPS with the original path. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L40a`. Read the prompt again with `cat ~/L40a.txt`. Verify runtime behavior separately.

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
  name: redirect
  namespace: cka-gw
spec:
  parentRefs:
  - name: edge
    sectionName: http
  hostnames:
  - app.example.com
  rules:
  - filters:
    - type: RequestRedirect
      requestRedirect:
        scheme: https
        statusCode: 301
```{{copy}}

</details>

Terminal help: `startexam help L40a`
