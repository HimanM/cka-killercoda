**Written checkpoint.** No cluster resources are provisioned.

An `HTTPRoute` in namespace `apps` needs to attach to listener `http` on `Gateway` `edge` in namespace `cka-gw` and forward to Service `web` in namespace `cka-gw`. Only namespaces labeled `gateway-access=allowed` may attach. Identify the listener field controlling cross-namespace route attachment and the resource kind authorizing cross-namespace backend references.

### Question

Name the listener field enabling cross-namespace routes and the kind authorizing backend access

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/G7.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

The grant covers HTTPRoutes from apps and only the named target. A controller can accept the attachment while refusing the backend. A NetworkPolicy may independently block traffic to the Pod.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read Accepted separately from ResolvedRefs. A permitted route can still lack authorization to use a backend. Check the grant in the target namespace and restrict it to the required source kind and destination.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/G7.answer`

```plain
allowedRoutes ReferenceGrant
```{{copy}}

**01   Listener owner   /   permit attachment**

**insert under the http listener**

```yaml
allowedRoutes:
  namespaces:
    from: Selector
    selector:
      matchLabels:
        gateway-access: allowed
```{{copy}}

The authorized namespace owner labels apps. In `HTTPRoute` `app-route` in namespace `apps`, use the baseline structure with `namespace: cka-gw` on both the `edge` `parentRef` and the `web` `backendRef`. Keep the hostname app.example.com. This selector also restricts same-namespace Routes.

**02   Backend owner   /   permit the reference**

**web-grant.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: ReferenceGrant
metadata:
  name: web-from-apps
  namespace: cka-gw
spec:
  from:
    - group: gateway.networking.k8s.io
      kind: HTTPRoute
      namespace: apps
  to:
    - group: ""
      kind: Service
      name: web
```{{copy}}

```bash
alias k=kubectl
k api-resources --api-group=gateway.networking.k8s.io
k apply --dry-run=server -f web-grant.yaml
k apply -f web-grant.yaml
k -n apps describe httproute app-route
```{{copy}}

The grant covers HTTPRoutes from apps and only the named target. A controller can accept the attachment while refusing the backend. A NetworkPolicy may independently block traffic to the Pod.

</details>

Terminal help: startexam help G7
