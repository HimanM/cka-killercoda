## m11 · Timed case 11

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Route shop/store targets data/orders. Its attachment succeeds but status reports RefNotPermitted. Authorize HTTPRoutes from shop to reference only that Service in data.

Use the supplied scenario evidence. No Gateway controller is required.

**Question**

Give the permission kind, its namespace and the permitted target name

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/m11.answer`

Select **Check** after solving. For details run `verifyexam m11`. Read the prompt again with `cat ~/m11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read Accepted separately from ResolvedRefs. A permitted route can still lack authorization to use a backend. Check the grant in the target namespace and restrict it to the required source kind and destination.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[ReferenceGrant](https://gateway-api.sigs.k8s.io/reference/api-types/referencegrant/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/m11.answer`

```plain
ReferenceGrant data orders
```{{copy}}

**11   Authorize the exact backend**

The existing route in shop already points to orders in data. Its parent accepted it. Create the authorization in the namespace containing the referenced object. Confirm v1 is served before applying this example.

```bash
kubectl api-resources --api-group=gateway.networking.k8s.io
```{{copy}}

**grant.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: ReferenceGrant
metadata:
  name: orders-from-shop
  namespace: data
spec:
  from:
    - group: gateway.networking.k8s.io
      kind: HTTPRoute
      namespace: shop
  to:
    - group: ""
      kind: Service
      name: orders
```{{copy}}

```bash
alias k=kubectl
k apply -f grant.yaml
kubectl -n shop describe httproute store
kubectl -n data get svc orders
```{{copy}}

Check ResolvedRefs=True on the intended parent. The grant covers every HTTPRoute in shop referencing data/orders. It cannot select an individual source route.

</details>

Terminal help: `startexam help m11`
