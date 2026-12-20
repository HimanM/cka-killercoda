## m10 · Timed case 10

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

On the public GatewayClass, build shop/edge and an HTTPRoute for store.lab/api. The backend is shop/api on Service port 80. Preserve the URL and demonstrate a successful response.

Use the supplied scenario evidence. No Gateway controller is required.

**Question**

Name the two Gateway API kinds to create and the backend Service port

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/m10.answer`

Select **Check** after solving. For details run `verifyexam m10`. Read the prompt again with `cat ~/m10.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the class and listener before attaching a route. Match the parent name, namespace and sectionName. Confirm the Gateway is Programmed, then inspect the conditions for the intended route parent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/m10.answer`

```plain
Gateway HTTPRoute 80
```{{copy}}

**10   Attach the route to the named listener**

**edge.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata: {name: edge, namespace: shop}
spec:
  gatewayClassName: public
  listeners:
    - {name: http, port: 80, protocol: HTTP, hostname: store.lab}
---
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata: {name: store, namespace: shop}
spec:
  parentRefs:
    - {name: edge, sectionName: http}
  hostnames:
    - store.lab
  rules:
    - matches:
        - path: {type: PathPrefix, value: /api}
      backendRefs:
        - {name: api, port: 80}
```{{copy}}

```bash
alias k=kubectl
k apply -f edge.yaml
kubectl -n shop describe gateway edge
kubectl -n shop describe httproute store
```{{copy}}

Read the reported Gateway address and use it in place of the example IP. Verify the parent’s Accepted and ResolvedRefs conditions and the Gateway’s Programmed condition.

```bash
curl -fsS -H 'Host: store.lab' http://10.0.0.40/api/health
```{{copy}}

The backend must serve the preserved path. A direct request to /health does not establish that /api/health exists.

</details>

Terminal help: `startexam help m10`
