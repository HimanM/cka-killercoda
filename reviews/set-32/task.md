## L47a · Distinguish two port failures

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 27   /   A backendRef uses the Pod port 8080 while the Service publishes 80. The route reports a reference problem.

**Question**

Give the correct numeric route backend port

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L47a.answer`

Select **Check** after solving. For details run `verifyexam L47a`. Read the prompt again with `cat ~/L47a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L47a.answer`

```plain
80
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get svc web -o yaml
k -n cka-gw get endpointslice -l kubernetes.io/service-name=web -o yaml
k -n cka-gw edit httproute web-route
```{{copy}}

Set the backendRef port to the published 80. The resolved slice port can remain 8080. Verify reference conditions and a response from web through the Gateway.

</details>

Terminal help: `startexam help L47a`
