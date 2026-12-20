## L39a · Repair the parent and terminate TLS

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 11   /   The route names listener web but Gateway edge exposes only http. Preserve the backend.

**Question**

Give the parent field and corrected listener

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L39a.answer`

Select **Check** after solving. For details run `verifyexam L39a`. Read the prompt again with `cat ~/L39a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L39a.answer`

```plain
sectionName http
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get gateway edge -o yaml
k -n cka-gw edit httproute web-route
k -n cka-gw describe httproute web-route
```{{copy}}

Change parentRefs[0].sectionName to http for the intended parent. Verify the current condition for that parent. A Service named web is unrelated to a listener named http.

</details>

Terminal help: `startexam help L39a`
