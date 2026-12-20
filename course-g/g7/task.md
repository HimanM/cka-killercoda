## G7 · Authorize a shared Gateway narrowly

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A Route in apps needs to use the http listener on cka-gw/edge and the Service cka-gw/web. Only namespaces with gateway-access=allowed may attach. Confirm the served ReferenceGrant version before using this example.

**Question**

Name the listener field enabling cross-namespace routes and the kind authorizing backend access

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/G7.answer`

Select **Check** after solving. For details run `verifyexam G7`. Read the prompt again with `cat ~/G7.txt`. Verify runtime behavior separately.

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

The authorized namespace owner labels apps. In apps/app-route use the G2 structure with namespace cka-gw on both the edge parentRef and the web backendRef. Keep the hostname app.example.com. This selector also restricts same-namespace Routes.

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

Terminal help: `startexam help G7`
