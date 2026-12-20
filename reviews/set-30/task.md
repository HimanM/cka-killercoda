## L41a · Two different namespace permissions

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 15   /   Allow attachment to listener http only from namespaces labeled gateway-access=allowed. The route is in apps.

**Question**

Give the allowedRoutes namespaces.from value and label in key=value form

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L41a.answer`

Select **Check** after solving. For details run `verifyexam L41a`. Read the prompt again with `cat ~/L41a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L41a.answer`

```plain
Selector gateway-access=allowed
```{{copy}}

```bash
alias k=kubectl
k get ns apps --show-labels
k label ns apps gateway-access=allowed
k -n cka-gw edit gateway edge
```{{copy}}

Apply the label only when delegated that permission. Use the listener selector in G7 and set namespace cka-gw on the route’s parent. Check Accepted on the apps route and verify an unlabeled namespace cannot attach.

</details>

Terminal help: `startexam help L41a`
