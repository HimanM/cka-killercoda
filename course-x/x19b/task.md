**Written checkpoint.** No cluster resources are provisioned.

An application completes small DNS requests, while larger answers fail. UDP port `53` is allowed and TCP port `53` is denied. Prove the missing path before changing the rule.

### Question

Missing DNS transport and port

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X19b.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

An ordinary nslookup demonstrates one successful query. It cannot prove that TCP fallback works. Use dig +tcp when a suitable image is available.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the resolver actually used by the client. Check UDP and TCP 53 separately because a truncated response may require TCP. Retest name resolution and application access while preserving default isolation.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network policies**. Choose [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), then use Ctrl+F for `egress`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X19b.answer`

```plain
TCP 53
```{{copy}}

**Hold the client and query constant**

```bash
alias k=kubectl
k -n tools exec dnsutils -- dig api.shop.svc.cluster.local. A
k -n tools exec dnsutils -- dig +tcp api.shop.svc.cluster.local. A
k -n tools get netpol -o yaml
```{{copy}}

Check the actual resolver from the client. For direct CoreDNS access add TCP 53 alongside UDP 53 in the restricted DNS egress rule. Retest both queries and the original large response.

**When this test is inconclusive**

Look for a truncated response, EDNS size or MTU issue. A node-local cache changes the path. A lookup from a different Pod may use another policy or resolver entirely.

An ordinary nslookup demonstrates one successful query. It cannot prove that TCP fallback works. Use dig +tcp when a suitable image is available.

**Read the destination selector and allowed source together**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  podSelector:
    matchLabels:
      app: api
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: tools
```

</details>

Terminal help: startexam help X19b
