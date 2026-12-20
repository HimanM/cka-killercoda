## G2 · A complete HTTP routing baseline

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Use class cka-eg to listen on port 80. Accept the host app.example.com and forward to web:80. Save these two resources together. The line with three dashes separates YAML documents.

**Question**

Listener protocol and route kind

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/G2.answer`

Select **Check** after solving. For details run `verifyexam G2`. Read the prompt again with `cat ~/G2.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Keep the baseline unchanged on disk. Reapply it to reset edited fields between independent drills. A separately added route can still compete, so inventory other routes before testing.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the class and listener before attaching a route. Match the parent name, namespace and sectionName. Confirm the Gateway is Programmed, then inspect the conditions for the intended route parent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Gateway`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/G2.answer`

```plain
HTTP HTTPRoute
```{{copy}}

**edge-lab.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: edge
  namespace: cka-gw
spec:
  gatewayClassName: cka-eg
  listeners:
    - name: http
      protocol: HTTP
      port: 80
      hostname: app.example.com
---
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: web-route
  namespace: cka-gw
spec:
  parentRefs:
    - name: edge
      sectionName: http
  hostnames:
    - app.example.com
  rules:
    - backendRefs:
        - name: web
          port: 80
```{{copy}}

```bash
alias k=kubectl
k apply --dry-run=server -f edge-lab.yaml
k apply -f edge-lab.yaml
k -n cka-gw describe gateway edge
k -n cka-gw describe httproute web-route
```{{copy}}

The parent is in the same namespace. sectionName selects the listener. The route has no explicit match, so requests on this host default to the path prefix /. Verify status before moving to G3.

Keep the baseline unchanged on disk. Reapply it to reset edited fields between independent drills. A separately added route can still compete, so inventory other routes before testing.

</details>

Terminal help: `startexam help G2`
