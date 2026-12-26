**Written checkpoint.** No cluster resources are provisioned.

Default deny was applied to both namespaces. Adding an API ingress allow did not restore traffic.

### Question

Name the missing direction and the side on which it applies, client or server

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/L6a.answer`.

Select **Check** when finished.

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

Terminal help: startexam help L6a
