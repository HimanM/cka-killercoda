HTTPRoute `store` in namespace `shop` targets Service `orders` in namespace `data`. Attachment succeeds, but status reports `RefNotPermitted`. Authorize HTTPRoutes from namespace `shop` to reference only Service `orders` in namespace `data`.

Envoy Gateway is installed. Add a ReferenceGrant in the backend namespace authorizing only the source namespace's HTTPRoutes to access the single target Service, keeping the route and parent unchanged. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

Select **Check** when finished.

<details><summary>Tip</summary>

Inspect current generations and parent conditions. Check ~/gateway.txt for exact names.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read Accepted separately from ResolvedRefs. A permitted route can still lack authorization to use a backend. Check the grant in the target namespace and restrict it to the required source kind and destination.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[ReferenceGrant](https://gateway-api.sigs.k8s.io/reference/api-types/referencegrant/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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

Terminal help: startexam help m11
