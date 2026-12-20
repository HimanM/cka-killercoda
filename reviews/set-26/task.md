## L29a · A blocked request and a blocked lookup

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 09   /   After isolation, clients can resolve api.shop but connections time out. The backend listens on 8080.

**Question**

Give the two policy directions in connection order, then the server port

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L29a.answer`

Select **Check** after solving. For details run `verifyexam L29a`. Read the prompt again with `cat ~/L29a.txt`. Verify runtime behavior separately.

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

Save this line in `~/L29a.answer`

```plain
egress ingress 8080
```{{copy}}

```bash
alias k=kubectl
k -n tools get netpol -o yaml
k -n shop get netpol -o yaml
k -n tools exec probe -- wget -T 3 -O- http://10.244.2.8:8080/
```{{copy}}

If direct traffic also fails, match the source Pod and namespace on ingress and verify source egress. Authorize the correct destination port at the enforcement point. Check the implementation’s translation behavior. Retest direct and through the Service, then try a denied peer.

</details>

Terminal help: `startexam help L29a`
