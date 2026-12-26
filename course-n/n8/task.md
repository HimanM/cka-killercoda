**Written checkpoint.** No cluster resources are provisioned.

Configure a `Gateway` and `HTTPRoute` in namespace `shop` using accepted `GatewayClass` `public` to route HTTP requests for `store.lab` path `/api` to Service `api` on port `80` in namespace `shop`. Identify the `GatewayClass`, `HTTPRoute` hostname, and target Service port.

### Question

Gateway class, HTTPRoute hostname and Service port

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N8.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Apply with kubectl apply -f edge.yaml. Check the Gateway’s Programmed condition and the intended route parent’s Accepted and ResolvedRefs conditions. Then send a request with Host store.lab to /api/health.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the class and listener before attaching a route. Match the parent name, namespace and sectionName. Confirm the Gateway is Programmed, then inspect the conditions for the intended route parent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N8.answer`

```plain
public store.lab 80
```{{copy}}

**Who owns what**

The class identifies the implementation. The Gateway requests a listener. An HTTPRoute attaches by parentRefs and selects a Service. The proxy may contact endpoints directly. Creating CRDs alone does not provision a proxy.

**edge.yaml**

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
      protocol: HTTP
      port: 80
      hostname: store.lab
---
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

Apply with kubectl apply -f edge.yaml. Check the Gateway’s Programmed condition and the intended route parent’s Accepted and ResolvedRefs conditions. Then send a request with Host store.lab to /api/health.

</details>

Terminal help: startexam help N8
