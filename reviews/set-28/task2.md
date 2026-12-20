## L35b · Create the listener and attach the route

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 04   /   Route all matching requests through http to web on Service port 80.

**Question**

Give route kind, backend name and Service port

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L35b.answer`

Select **Check** after solving. For details run `verifyexam L35b`. Read the prompt again with `cat ~/L35b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the backend reference to a Service and use its published port. Resolve the target separately in the EndpointSlice. Compare response bodies to establish which backend actually served the request.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L35b.answer`

```plain
HTTPRoute web 80
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw describe httproute web-route
k -n cka-gw get endpointslice -l kubernetes.io/service-name=web
curl -i -H 'Host: app.example.com' http://127.0.0.1:8888/
```{{copy}}

Apply the second G2 document after the first, or use the combined file once. Check the specific parent has Accepted=True and ResolvedRefs=True. With the G3 proxy tunnel active the body should identify web.

Use the same hostname on the listener, route and test. A healthy proxy can reject a request for the wrong host.

</details>

Terminal help: `startexam help L35b`
