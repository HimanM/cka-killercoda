## L33a · The listener and its backend disagree

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 16   /   No traffic reaches a route. The parent Gateway exists but the named listener has zero attached routes.

**Question**

Name the parent reference field selecting a listener and listener field authorizing namespaces

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L33a.answer`

Select **Check** after solving. For details run `verifyexam L33a`. Read the prompt again with `cat ~/L33a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L33a.answer`

```plain
sectionName allowedRoutes
```{{copy}}

```bash
alias k=kubectl
k -n edge describe gateway edge
k -n shop get httproute orders -o yaml
```{{copy}}

Inspect the intended parent, listener name, accepted protocol, hostname overlap and allowedRoutes. Correct the mismatched field. Look for fresh Accepted=True on that parent and an increase in attachedRoutes. Verify a request with the exact host and path.

</details>

Terminal help: `startexam help L33a`
