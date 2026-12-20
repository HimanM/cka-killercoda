## L37b · Canary weights and the Service port

Gateway 08   /   An existing Service api publishes 8081 and targets container port 80. Traffic through the route fails.

Repair the backend port of cka-gw/shop. Use Service api and keep targetPort 80. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

Select **Check** after solving. For details run `verifyexam L37b`. Read the prompt again with `cat ~/L37b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Use cat ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the backend reference to a Service and use its published port. Resolve the target separately in the EndpointSlice. Compare response bodies to establish which backend actually served the request.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. For exact route fields, use the Gateway API reference and kubectl explain on the installed version.

**Worked solution**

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
    - name: api
      port: 8081
```{{copy}}

</details>

Terminal help: `startexam help L37b`
