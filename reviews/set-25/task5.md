## L28a · ClusterIP and NodePort fail separately

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 08   /   Every backend accepts direct requests. The Service IP fails from clients on w2 only.

**Question**

Which agent should be checked on a kube-proxy-based node, and which node?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L28a.answer`

Select **Check** after solving. For details run `verifyexam L28a`. Read the prompt again with `cat ~/L28a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

From the same client compare a Pod IP with the Service IP. If only the virtual address fails, check the node’s proxy or replacement agent. Port forwarding bypasses that normal data path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `kube-proxy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L28a.answer`

```plain
kube-proxy w2
```{{copy}}

```bash
alias k=kubectl
k -n shop get svc web -o yaml
k -n kube-system get pod -o wide --field-selector spec.nodeName=w2
k -n shop get endpointslice -l kubernetes.io/service-name=web -o yaml
```{{copy}}

If internalTrafficPolicy is Local and w2 has no local ready backend, this is expected. Otherwise find the active Service implementation. Compare its synchronized backend set and errors with a healthy worker. Restore the agent or its API access, then test the original client.

</details>

Terminal help: `startexam help L28a`
