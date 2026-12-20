## G1 · Three backends you can tell apart

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Prove whether a route sent the request to web, api or canary. Three identical nginx welcome pages would conceal a routing error. Prepare this disposable namespace once. Use the lab controller and class in N17.

**Question**

Three response body markers to distinguish backends, in prompt order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/G1.answer`

Select **Check** after solving. For details run `verifyexam G1`. Read the prompt again with `cat ~/G1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Pod replacement removes the temporary marker. Reapply that one line if a lab Pod changes. For a path such as /health, check access logs even when the response is 404.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the backend reference to a Service and use its published port. Resolve the target separately in the EndpointSlice. Compare response bodies to establish which backend actually served the request.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/G1.answer`

```plain
web api canary
```{{copy}}

**01   Separate the proxy from the applications**

The controller watches Gateway API objects and configures a proxy. The proxy accepts the HTTP request and selects an upstream Service. The Service port leads to an endpoint port. Application logs tell you which backend received it.

```bash
alias k=kubectl
k get gatewayclass cka-eg
k create ns cka-gw
k -n cka-gw create deploy web --image=nginx:alpine
k -n cka-gw create deploy api --image=nginx:alpine
k -n cka-gw create deploy canary --image=nginx:alpine
k -n cka-gw expose deploy web --port=80
k -n cka-gw expose deploy api --port=80
k -n cka-gw expose deploy canary --port=80
k -n cka-gw get svc,pods,endpointslices
```{{copy}}

Wait for one Ready Pod per Deployment. The generator reads each Deployment selector. Verify the three Services have distinct backends before changing any route.

**02   Leave a different response on each backend**

```bash
echo web | k -n cka-gw exec -i deploy/web \
  -- tee /usr/share/nginx/html/index.html
echo api | k -n cka-gw exec -i deploy/api \
  -- tee /usr/share/nginx/html/index.html
echo canary | k -n cka-gw exec -i deploy/canary -- tee \
  /usr/share/nginx/html/index.html
k -n cka-gw logs deploy/web --tail=3
```{{copy}}

The pipe supplies a word through standard input. The remote tee writes it into nginx’s default index and echoes it back. G2 defines the route. G3 sends a request through the generated proxy. The marker only affects the index path.

Pod replacement removes the temporary marker. Reapply that one line if a lab Pod changes. For a path such as /health, check access logs even when the response is 404.

**Follow the parent listener and backend Service port**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  parentRefs:
    - name: edge
      sectionName: http
  rules:
    - backendRefs:
        - name: api
          port: 80
```

</details>

Terminal help: `startexam help G1`
