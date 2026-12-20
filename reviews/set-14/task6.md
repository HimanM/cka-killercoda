## J10 · A DNS timeout after isolation

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Only clients in tools time out after a new policy. A direct Service IP works. A Pod in shop resolves the same name. Another worker uses a local resolver address. Decide whether to edit CoreDNS.

**Question**

Give the two transports to allow for DNS and the port, datagrams first

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J10.answer`

Select **Check** after solving. For details run `verifyexam J10`. Read the prompt again with `cat ~/J10.txt`. Verify runtime behavior separately.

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

Save this line in `~/J10.answer`

```plain
UDP TCP 53
```{{copy}}

**Compare equivalent clients**

```bash
alias k=kubectl
k -n tools exec probe -- cat /etc/resolv.conf
k -n tools exec probe -- nslookup kubernetes.default
k -n shop exec check -- nslookup kubernetes.default
k -n tools get netpol -o yaml
k -n kube-system get ds,svc
k -n kube-system get endpointslice \
  -l kubernetes.io/service-name=kube-dns -o wide
```{{copy}}

Start with source egress. If the resolver sends traffic to DNS Pods, the K12 policy permits both UDP and TCP 53 to the selected Pods. Match the actual labels. If node-local caching is active, inspect its DaemonSet, address and CNI policy semantics first. Allowing only the CoreDNS Pod selector may miss a host-network listener.

**Variant  /  internal names succeed, external names fail**

```bash
alias k=kubectl
k -n kube-system get cm coredns -o yaml
k -n kube-system logs -l k8s-app=kube-dns --tail=50
k -n tools exec probe -- nslookup web.shop
k -n tools exec probe -- nslookup example.org
```{{copy}}

Inspect the upstream resolver, the forward stanza and DNS Pod egress. If external traffic is intentionally blocked, leave it blocked.

**After an authorized Corefile repair**

With the reload plugin, allow time for propagation and check logs for reload errors. Confirm resolution from the original Pod. If a restart is actually needed and requested, confirm the controller name and capacity before rolling it.

```bash
alias k=kubectl
k -n kube-system rollout restart deploy/coredns
k -n kube-system rollout status deploy/coredns
```{{copy}}

A timeout, NXDOMAIN and a refused TCP connection point to different tests. Capture the exact error before changing shared DNS infrastructure.

</details>

Terminal help: `startexam help J10`
