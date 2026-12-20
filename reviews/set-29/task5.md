## L40a · Redirect the client or rewrite upstream

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 13   /   After HTTPS succeeds, redirect HTTP clients permanently and retain their request path.

**Question**

Give filter type and HTTP permanent redirect status supported by the v1 baseline

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L40a.answer`

Select **Check** after solving. For details run `verifyexam L40a`. Read the prompt again with `cat ~/L40a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L40a.answer`

```plain
RequestRedirect 301
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get httproute -o yaml
k apply -f force-https.yaml
curl -I -H 'Host: app.example.com' http://127.0.0.1:8888/cart
```{{copy}}

Move the forwarding route to https first. Attach G6’s redirect-only route to http. Verify 301 and a Location pointing to HTTPS with /cart. Do not follow the redirect during this check.

</details>

Terminal help: `startexam help L40a`
