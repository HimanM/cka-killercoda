## L41b · Two different namespace permissions

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 16   /   That route now needs the Service web in cka-gw. The parent accepts it but backend access is denied.

**Question**

Give the authorization kind, target namespace and source namespace

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L41b.answer`

Select **Check** after solving. For details run `verifyexam L41b`. Read the prompt again with `cat ~/L41b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L41b.answer`

```plain
ReferenceGrant cka-gw apps
```{{copy}}

```bash
alias k=kubectl
k -n apps describe httproute app-route
k apply -f web-grant.yaml
k -n apps get httproute app-route -o yaml
```{{copy}}

The owner of web creates the G7 ReferenceGrant in cka-gw allowing HTTPRoutes from apps to the Service named web. Check ResolvedRefs and make an actual request. Attachment and backend permissions can fail independently.

Keep the grant’s target name. Omitting it would extend the permission to all Services of that kind in the namespace.

</details>

Terminal help: `startexam help L41b`
