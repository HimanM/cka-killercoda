## L40b · Redirect the client or rewrite upstream

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 14   /   On the original HTTP baseline, forward /app to / on web. The browser must keep its URL.

**Question**

Give filter type and prefix replacement type

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L40b.answer`

Select **Check** after solving. For details run `verifyexam L40b`. Read the prompt again with `cat ~/L40b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the response code and Location before following a redirect. A rewrite changes what the upstream receives while the client URL stays fixed. Confirm the backend path independently.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP path redirects and rewrites](https://gateway-api.sigs.k8s.io/guides/user-guides/http-redirect-rewrite/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L40b.answer`

```plain
URLRewrite ReplacePrefixMatch
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw edit httproute web-route
curl -i -H 'Host: app.example.com' http://127.0.0.1:8888/app
k -n cka-gw logs deploy/web --tail=5
```{{copy}}

Use PathPrefix with ReplacePrefixMatch and the G6 URLRewrite filter. The selected backend should log GET / and the client should see web without a redirect. Confirm the installed implementation supports rewriting.

A redirect and a rewrite cannot share the same rule. Restore the original baseline between these two drills.

</details>

Terminal help: `startexam help L40b`
