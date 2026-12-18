## N9 · Resolve cross-namespace references

Gateway edge is in edge. HTTPRoute store is in shop. Its backend Service orders is in data. Identify which namespace must authorize each relationship.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the namespace that controls attachment, then the namespace hosting the required ReferenceGrant

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N9.answer`

Select **Check** after solving. For details run `verifyexam N9`. Read the prompt again with `cat ~/N9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The grant permits HTTPRoutes in shop to reference this named Service. It cannot single out one route by name. Older bundles may serve v1beta1. Neither mechanism replaces NetworkPolicy.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/N9.answer`

```plain
edge data
```{{copy}}

**Gate 1   May the route attach to the listener?**

Set parentRefs on the route to name edge, namespace edge and sectionName http. In the Gateway’s http listener, select the route namespace. This fragment belongs under that listener.

**listener fragment**

```yaml
allowedRoutes:
  namespaces:
    from: Selector
    selector:
      matchLabels:
        kubernetes.io/metadata.name: shop
```{{copy}}

**Gate 2   May that route reference the Service?**

Set the backendRef to name orders, namespace data and port 80. The owner of data authorizes this reference. Check the served version with kubectl api-resources first.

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

**Read the evidence**

An attachment rejection such as NotAllowedByListeners points to gate 1. Accepted=True with ResolvedRefs=False and RefNotPermitted points to gate 2. After the correction, inspect status.parents for the correct Gateway and make a real request.

The grant permits HTTPRoutes in shop to reference this named Service. It cannot single out one route by name. Older bundles may serve v1beta1. Neither mechanism replaces NetworkPolicy.

</details>

Terminal help: `startexam help N9`
