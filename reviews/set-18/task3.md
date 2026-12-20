## L5a · Namespace failure or DNS outage

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 08   /   A client in tools resolves api.shop but fails to resolve api. Clients in shop use api successfully.

**Question**

Shortest namespace-qualified DNS name for this caller

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L5a.answer`

Select **Check** after solving. For details run `verifyexam L5a`. Read the prompt again with `cat ~/L5a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the client search suffix and resolver address. Compare the short name with a fully qualified name from the same Pod, then repeat from another node. A scope-specific failure narrows the component to investigate.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `resolv.conf`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L5a.answer`

```plain
api.shop
```{{copy}}

```bash
alias k=kubectl
k -n tools exec probe -- cat /etc/resolv.conf
k -n tools exec probe -- nslookup api.shop
k -n tools exec probe -- nslookup kubernetes.default
```{{copy}}

The short name searches tools first. Use api.shop or the full name with the observed cluster domain. If even kubernetes.default times out only in tools, inspect egress and the actual resolver IP. Verify from the original Pod.

</details>

Terminal help: `startexam help L5a`
