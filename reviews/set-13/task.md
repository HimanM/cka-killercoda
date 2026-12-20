## G6 · Redirects and rewrites in working YAML

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Choose a redirect to change the URL seen by the browser. Choose a rewrite when the browser should retain the URL and the upstream application needs a different path.

**Question**

Filter types for client-visible redirection and upstream-only rewriting, in order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/G6.answer`

Select **Check** after solving. For details run `verifyexam G6`. Read the prompt again with `cat ~/G6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the first response without curl -L. Redirects return Location. For a rewrite compare the URL requested by the client with the path in the application access log.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the response code and Location before following a redirect. A rewrite changes what the upstream receives while the client URL stays fixed. Confirm the backend path independently.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP path redirects and rewrites](https://gateway-api.sigs.k8s.io/guides/user-guides/http-redirect-rewrite/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/G6.answer`

```plain
RequestRedirect URLRewrite
```{{copy}}

**01   Move the client to HTTPS**

First verify HTTPS and move the catch-all forwarding route off http. Otherwise another catch-all may take precedence. Save the following as a separate route.

**force-https.yaml**

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: force-https
  namespace: cka-gw
spec:
  parentRefs:
    - name: edge
      sectionName: http
  hostnames:
    - app.example.com
  rules:
    - filters:
        - type: RequestRedirect
          requestRedirect:
            scheme: https
            statusCode: 301
```{{copy}}

**02   Strip a prefix at the proxy**

For an independent exercise on the original G2 route, use this item under rules. First confirm implementation support for URLRewrite.

**replace the forwarding rule**

```yaml
- matches:
    - path: {type: PathPrefix, value: /app}
  filters:
    - type: URLRewrite
      urlRewrite:
        path:
          type: ReplacePrefixMatch
          replacePrefixMatch: /
  backendRefs:
    - name: web
      port: 80
```{{copy}}

Inspect the first response without curl -L. Redirects return Location. For a rewrite compare the URL requested by the client with the path in the application access log.

</details>

Terminal help: `startexam help G6`
