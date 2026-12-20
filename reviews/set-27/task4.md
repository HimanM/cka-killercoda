## L33b · The listener and its backend disagree

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 17   /   The same route now attaches, but ResolvedRefs is false with RefNotPermitted. It targets a Service in data.

**Question**

Which permission object and target namespace are needed?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L33b.answer`

Select **Check** after solving. For details run `verifyexam L33b`. Read the prompt again with `cat ~/L33b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L33b.answer`

```plain
ReferenceGrant data
```{{copy}}

```bash
alias k=kubectl
k -n data get svc inventory
k -n data get referencegrant -o yaml
k -n shop describe httproute orders
```{{copy}}

Confirm the requested Service and port. The backend owner in data grants the shop HTTPRoute access to the named Service using N9. Avoid a grant to every Service. Check ResolvedRefs and ready endpoints before retesting the original route.

Fix the exact parent or reference that failed. A route can attach to one Gateway and be rejected by another.

</details>

Terminal help: `startexam help L33b`
