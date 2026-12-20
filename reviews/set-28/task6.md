## L37b · Canary weights and the Service port

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 08   /   An existing Service api publishes 8081 and targets container port 80. Traffic through the route fails.

**Question**

Give the correct backend reference port

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L37b.answer`

Select **Check** after solving. For details run `verifyexam L37b`. Read the prompt again with `cat ~/L37b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the backend reference to a Service and use its published port. Resolve the target separately in the EndpointSlice. Compare response bodies to establish which backend actually served the request.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP traffic splitting](https://gateway-api.sigs.k8s.io/guides/user-guides/traffic-splitting/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L37b.answer`

```plain
8081
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get svc api -o yaml
k -n cka-gw describe httproute web-route
k -n cka-gw edit httproute web-route
```{{copy}}

Use 8081 in the api backendRef. Verify that the slice still resolves to port 80. Recheck ResolvedRefs and the request. Do not change the listener or container to match the Service.

Weights operate within one selected rule. Two competing routes with identical matches do not define a percentage split.

</details>

Terminal help: `startexam help L37b`
