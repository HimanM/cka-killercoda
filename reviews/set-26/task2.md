## L29b · A blocked request and a blocked lookup

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 10   /   The client still reaches a known Pod IP. A newly added default-deny egress policy broke all name lookups.

**Question**

Give protocol names and destination port needed for normal DNS, UDP first

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L29b.answer`

Select **Check** after solving. For details run `verifyexam L29b`. Read the prompt again with `cat ~/L29b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Follow the request in both directions of policy evaluation. The client must be allowed to send and the server to receive. Test the numeric application address separately from its DNS name.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `egress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L29b.answer`

```plain
UDP TCP 53
```{{copy}}

```bash
alias k=kubectl
k -n tools exec probe -- cat /etc/resolv.conf
k -n tools exec probe -- nslookup kubernetes.default
k -n kube-system get svc kube-dns -o wide
```{{copy}}

Identify the resolver actually used. Permit UDP and TCP 53 to the correct resolver path using the cluster’s policy implementation. A link-local NodeLocal cache can need a different rule. Verify a known cluster name and repeat the original application request.

A successful DNS lookup says nothing about the backend port. Retest the complete path after every repair.

</details>

Terminal help: `startexam help L29b`
