## L36b · An exact path and a beta header

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 06   /   Start again from G2. Only requests with X-Version set to beta should reach canary.

**Question**

Give the HTTPRoute match list key, header name and value

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L36b.answer`

Select **Check** after solving. For details run `verifyexam L36b`. Read the prompt again with `cat ~/L36b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L36b.answer`

```plain
headers X-Version beta
```{{copy}}

```bash
curl -H 'Host: app.example.com' -H 'X-Version: beta' http://127.0.0.1:8888/
curl -H 'Host: app.example.com' http://127.0.0.1:8888/
```{{copy}}

Add the G4 header match to the canary rule. Preserve an unconditional fallback to web. Expect canary then web. If both reach canary, inspect whether a separate empty match accidentally matches everything.

A single match can combine a path and a header. Separate matches in the same rule provide alternatives.

</details>

Terminal help: `startexam help L36b`
