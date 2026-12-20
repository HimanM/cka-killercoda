## N8 · Build a Gateway and attach a route

Send HTTP requests for store.lab/api to shop/api port 80 using the accepted GatewayClass public. Place both resources in shop. The cluster already runs the corresponding controller.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Gateway class, HTTPRoute hostname and Service port

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N8.answer`

Select **Check** after solving. For details run `verifyexam N8`. Read the prompt again with `cat ~/N8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Apply with kubectl apply -f edge.yaml. Check the Gateway’s Programmed condition and the intended route parent’s Accepted and ResolvedRefs conditions. Then send a request with Host store.lab to /api/health.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the class and listener before attaching a route. Match the parent name, namespace and sectionName. Confirm the Gateway is Programmed, then inspect the conditions for the intended route parent.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. For exact route fields, use the Gateway API reference and kubectl explain on the installed version.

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

Terminal help: `startexam help N8`
