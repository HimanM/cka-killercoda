## L16a · Two independent attachment checks

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 24   /   Route orders exists but does not attach to a shared Gateway. Its namespace is shop and the Gateway lives in edge.

**Question**

Which listener field governs permission to attach from shop?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L16a.answer`

Select **Check** after solving. For details run `verifyexam L16a`. Read the prompt again with `cat ~/L16a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L16a.answer`

```plain
allowedRoutes
```{{copy}}

```bash
alias k=kubectl
k -n shop get httproute orders -o yaml
k -n edge get gateway edge -o yaml
k get ns shop --show-labels
```{{copy}}

Read status.parents for this specific parent. Include namespace edge on the parentRef. If the listener uses a namespace selector, check the authorized label on shop. Confirm the matching parent reports Accepted=True.

</details>

Terminal help: `startexam help L16a`
