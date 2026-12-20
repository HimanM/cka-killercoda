## J14 · Read the results of a policy test

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The J13 baseline succeeded for both clients. Score each possible result and explain why a second policy can silently widen access.

**Question**

The only allow selects good. Give expected results for good then bad using allow or deny

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J14.answer`

Select **Check** after solving. For details run `verifyexam J14`. Read the prompt again with `cat ~/J14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

An empty ingress list allows no incoming traffic through that policy. An ingress list containing one empty rule allows all incoming traffic. An empty podSelector targets every Pod in the policy namespace.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Prove both clients can reach the same live Pod IP before isolation. Repeat both tests afterward. Flannel by itself supplies connectivity without policy enforcement. Check for a policy engine and provider-specific denies.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `Prerequisites`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J14.answer`

```plain
allow deny
```{{copy}}

**After applying only-good**

Good / bad · Conclusion and next check  

Succeeds / fails · The expected distinction appeared. Confirm bad still resolves any required names separately. Repeat with a new connection.  

Succeeds / succeeds · Confirm the live server labels, policy namespace and all other ingress allows. Check for a functioning policy engine on the destination node.  

Fails / fails · Verify the original IP is still current. Check the sender labels, source egress, process health and platform-wide policies.  

Fails / succeeds · Compare the actual client identities. Check whether an allow rule selected the opposite label or egress differs between clients.  

```bash
alias k=kubectl
k -n policytrial get pods -o wide --show-labels
k -n policytrial get netpol -o yaml
k -n policytrial describe netpol only-good
```{{copy}}

**Variant   Two dashes change the meaning**

This peer admits only role=good Pods inside tools. Place both selectors under a single dash beneath from.

**one peer inside an ingress rule**

```yaml
from:
  - namespaceSelector:
      matchLabels:
        kubernetes.io/metadata.name: tools
    podSelector:
      matchLabels:
        role: good
```{{copy}}

A second dash before podSelector turns the peers into alternatives. It permits every Pod in tools plus role=good Pods from the policy’s own namespace. That grants more access than intended.

**Finish the lab**

Use a fresh playground for the next exercise. On a reusable lab, remove only the disposable policytrial namespace you created, after checking its contents.

An empty ingress list allows no incoming traffic through that policy. An ingress list containing one empty rule allows all incoming traffic. An empty podSelector targets every Pod in the policy namespace.

</details>

Terminal help: `startexam help J14`
