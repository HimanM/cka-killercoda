## L6a · Two ways to lose policy connectivity

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 10   /   Default deny was applied to both namespaces. Adding an API ingress allow did not restore traffic.

**Question**

Name the missing direction and the side on which it applies, client or server

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L6a.answer`

Select **Check** after solving. For details run `verifyexam L6a`. Read the prompt again with `cat ~/L6a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the resolver actually used by the client. Check UDP and TCP 53 separately because a truncated response may require TCP. Retest name resolution and application access while preserving default isolation.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `egress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L6a.answer`

```plain
egress client
```{{copy}}

```bash
alias k=kubectl
k -n tools get netpol -o yaml
k -n shop get netpol -o yaml
k get ns tools shop --show-labels
```{{copy}}

Identify all policies selecting each endpoint. If the source is egress-isolated it also needs permission to reach the destination Pod port. Restore the narrow egress path and the actual DNS path. Confirm one intended client succeeds and a control client still fails.

</details>

Terminal help: `startexam help L6a`
