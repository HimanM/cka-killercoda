## L36a · An exact path and a beta header

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 05   /   Send exactly /health to api and everything else to web. No rewrite is allowed.

**Question**

Give the path match type for the health rule and fallback match type for slash

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L36a.answer`

Select **Check** after solving. For details run `verifyexam L36a`. Read the prompt again with `cat ~/L36a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare specific matches with the fallback rule. Test both a matching request and a near miss. For weighting, repeat requests and compare the trend since one response cannot prove a distribution.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L36a.answer`

```plain
Exact PathPrefix
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw edit httproute web-route
curl -i -H 'Host: app.example.com' http://127.0.0.1:8888/health
curl -i -H 'Host: app.example.com' http://127.0.0.1:8888/health/child
```{{copy}}

Use the Exact rule and fallback in G4. Inspect access logs in api and web. An nginx backend can return 404 for a correctly routed path it does not serve. The child belongs to web.

</details>

Terminal help: `startexam help L36a`
