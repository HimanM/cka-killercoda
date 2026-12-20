## X5b · The request works on only one path

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   A developer proves that port-forward works but a real client cannot reach the same app. Determine what that test skipped.

**Question**

Does successful port-forward prove that Service IP forwarding and policy both work? Answer yes or no

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X5b.answer`

Select **Check** after solving. For details run `verifyexam X5b`. Read the prompt again with `cat ~/X5b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

When one request in three fails, inspect every endpoint and port group before changing CoreDNS. Session affinity and connection reuse can hide a bad replica.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

From the same client compare a Pod IP with the Service IP. If only the virtual address fails, check the node’s proxy or replacement agent. Port forwarding bypasses that normal data path.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `kube-proxy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X5b.answer`

```plain
no
```{{copy}}

**Answer B   Reconstruct the ordinary path**

```bash
alias k=kubectl
k -n tools exec probe -- nslookup api.shop
k -n tools exec probe -- wget -T 3 -O- http://api.shop/health
k -n tools get netpol -o yaml
k -n shop get netpol -o yaml
```{{copy}}

A port-forward reaches a selected Pod through the API path. It cannot establish whether the client can resolve DNS, reach the Service VIP or pass the original network policy. Use J1 to compare direct Pod IP and numeric Service IP from probe.

When one request in three fails, inspect every endpoint and port group before changing CoreDNS. Session affinity and connection reuse can hide a bad replica.

**Compare the EndpointSlice backend port and readiness**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
ports:
  - port: 8080
    protocol: TCP
endpoints:
  - addresses: ["10.244.2.8"]
    conditions:
      ready: true
```

</details>

Terminal help: `startexam help X5b`
