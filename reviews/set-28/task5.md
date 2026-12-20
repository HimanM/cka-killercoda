## L37a · Canary weights and the Service port

Gateway 07   /   Send about one fifth of traffic to canary and the rest to web. Leave replica counts unchanged.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give minimum integer weights for web then canary

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L37a.answer`

Select **Check** after solving. For details run `verifyexam L37a`. Read the prompt again with `cat ~/L37a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare specific matches with the fallback rule. Test both a matching request and a near miss. For weighting, repeat requests and compare the trend since one response cannot prove a distribution.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. For exact route fields, use the Gateway API reference and kubectl explain on the installed version.

**Worked solution**

Save this line in `~/L37a.answer`

```plain
4 1
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw edit httproute web-route
k -n cka-gw get httproute web-route -o yaml
curl -H 'Host: app.example.com' http://127.0.0.1:8888/
```{{copy}}

Set backendRefs for web:80 and canary:80 in a single rule. Assign weights 80 and 20. Repeat the request with the Up arrow. The configured fraction is 20 divided by 100. A short random sample need not match it exactly.

</details>

Terminal help: `startexam help L37a`
