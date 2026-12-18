## X19b · A resolver works only for some clients

B   The application completes small DNS requests. Larger answers fail. UDP 53 is allowed and TCP 53 is denied. Prove the missing path before changing the rule.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Missing DNS transport and port

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X19b.answer`

Select **Check** after solving. For details run `verifyexam X19b`. Read the prompt again with `cat ~/X19b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

An ordinary nslookup demonstrates one successful query. It cannot prove that TCP fallback works. Use dig +tcp when a suitable image is available.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/X19b.answer`

```plain
TCP 53
```{{copy}}

**Answer B   Hold the client and query constant**

```bash
alias k=kubectl
k -n tools exec dnsutils -- dig api.shop.svc.cluster.local. A
k -n tools exec dnsutils -- dig +tcp api.shop.svc.cluster.local. A
k -n tools get netpol -o yaml
```{{copy}}

Check the actual resolver from the client. For direct CoreDNS access add TCP 53 alongside UDP 53 in the same restricted DNS rule as in N6. Retest both queries and the original large response.

**When this test is inconclusive**

Look for a truncated response, EDNS size or MTU issue. A node-local cache changes the path. A lookup from a different Pod may use another policy or resolver entirely.

An ordinary nslookup demonstrates one successful query. It cannot prove that TCP fallback works. Use dig +tcp when a suitable image is available.

</details>

Terminal help: `startexam help X19b`
