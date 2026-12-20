## L42a · Missing references and empty backends

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 17   /   The route names web-typo. Resolve BackendNotFound without creating another Service.

**Question**

Give the corrected backend name

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L42a.answer`

Select **Check** after solving. For details run `verifyexam L42a`. Read the prompt again with `cat ~/L42a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the exact parent status entry, listener name, allowed namespace and overlapping hostnames. An attachment failure occurs before backend routing. Recheck Accepted for the same listener after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L42a.answer`

```plain
web
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get svc
k -n cka-gw edit httproute web-route
k -n cka-gw describe httproute web-route
```{{copy}}

Correct the intended backendRef name to web and compare its port with the Service. Confirm the current generation resolves its references. Test / with app.example.com.

</details>

Terminal help: `startexam help L42a`
