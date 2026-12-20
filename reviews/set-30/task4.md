## L42b · Missing references and empty backends

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 18   /   The name is now correct but web selects app=wrong. No healthy backend receives the request.

**Question**

The backend Pods have app=web. Give the repaired selector in key=value form

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L42b.answer`

Select **Check** after solving. For details run `verifyexam L42b`. Read the prompt again with `cat ~/L42b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read Accepted separately from ResolvedRefs. A permitted route can still lack authorization to use a backend. Check the grant in the target namespace and restrict it to the required source kind and destination.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `HTTPRoute`. Check the installed version with kubectl explain.

[ReferenceGrant](https://gateway-api.sigs.k8s.io/reference/api-types/referencegrant/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L42b.answer`

```plain
app=web
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get pods --show-labels
k -n cka-gw edit svc web
k -n cka-gw get endpointslice -l kubernetes.io/service-name=web -o yaml
```{{copy}}

Set the intended selector to app=web after checking the deployed labels. Confirm ready addresses point to web Pods and the response identifies web. Keep the Service IP and route intact.

A reference can resolve to an existing Service with zero ready endpoints. Inspect the backend inventory separately.

</details>

Terminal help: `startexam help L42b`
