## L16b · Two independent attachment checks

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 30   /   Attachment is permitted but the route still misses listener secure. The HTTPS listener only serves store.lab.

**Question**

Give the required sectionName and matching hostname

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L16b.answer`

Select **Check** after solving. For details run `verifyexam L16b`. Read the prompt again with `cat ~/L16b.txt`. Verify runtime behavior separately.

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

Save this line in `~/L16b.answer`

```plain
secure store.lab
```{{copy}}

```bash
alias k=kubectl
k -n shop describe httproute orders
k -n edge describe gateway edge
```{{copy}}

Check parentRefs.sectionName against the listener name, then intersect the route hostnames with store.lab. Correct the intended name and host on the route. Confirm the current generation has Accepted and ResolvedRefs true. Test the HTTPS hostname.

Granting backend permission does not select a listener. Listener policy, route attachment and backend authorization are separate decisions.

</details>

Terminal help: `startexam help L16b`
