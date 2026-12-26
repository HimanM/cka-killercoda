On GatewayClass `public`, build Gateway `edge` and an HTTPRoute in namespace `shop` for `store.lab` path `/api` targeting Service `api` in namespace `shop` on port `80`. Preserve the URL path and demonstrate a successful response.

Envoy Gateway is installed. Use GatewayClass `public` to create Gateway `edge` and HTTPRoute `store` in namespace `shop` with listener `http` on port `80`, hostname `store.lab`, and `PathPrefix` `/api` to Service `api` on port `80`. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Check ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the class and listener before attaching a route. Match the parent name, namespace and sectionName. Confirm the Gateway is Programmed, then inspect the conditions for the intended route parent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
vi repair.yaml
kubectl apply -f repair.yaml
```{{copy}}



```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: edge
  namespace: shop
spec:
  gatewayClassName: public
  listeners:
  - name: http
    hostname: store.lab
    port: 80
    protocol: HTTP
```{{copy}}

Separate the documents with `---` in repair.yaml.

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: store
  namespace: shop
spec:
  parentRefs:
  - name: edge
    sectionName: http
  hostnames:
  - store.lab
  rules:
  - matches:
    - path:
        type: PathPrefix
        value: /api
    backendRefs:
    - name: api
      port: 80
```{{copy}}

</details>

Terminal help: startexam help m10
