## J29 · DNS works on one node only

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Two tools Pods with the same labels select the same policies. Only probe-b on w2 cannot resolve web.shop. The application IP works from both. CoreDNS has Ready replicas. Find the first different hop.

**Question**

The file listing resolvers in a Pod and the conventional DNS Service in kube-system

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J29.answer`

Select **Check** after solving. For details run `verifyexam J29`. Read the prompt again with `cat ~/J29.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Substitute the observed name. Use current logs if the container never restarted. For a failed cache rollout fix the reported mount, config or binding error, wait for the DaemonSet and retry through the default resolver.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the client search suffix and resolver address. Compare the short name with a fully qualified name from the same Pod, then repeat from another node. A scope-specific failure narrows the component to investigate.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `resolv.conf`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J29.answer`

```plain
/etc/resolv.conf kube-dns
```{{copy}}

**01   Read the resolvers actually used**

```bash
alias k=kubectl
k -n tools get pod probe-a probe-b -o wide --show-labels
k -n tools exec probe-a -- cat /etc/resolv.conf
k -n tools exec probe-b -- cat /etc/resolv.conf
k -n kube-system get svc kube-dns -o wide
k -n kube-system get endpointslice -l kubernetes.io/service-name=kube-dns
k -n kube-system get ds,pod -o wide | grep -i dns
```{{copy}}

In this case the Pods use 169.254.20.10, the Service uses 10.96.0.10, and a Ready CoreDNS Pod is 10.244.1.7. Confirm each address and the cluster domain. Use a client with nslookup.

**02   Compare three destinations from the failing client**

```bash
alias k=kubectl
k -n tools exec probe-b -- nslookup web.shop.svc.cluster.local. 169.254.20.10
k -n tools exec probe-b -- nslookup web.shop.svc.cluster.local. 10.96.0.10
k -n tools exec probe-b -- nslookup web.shop.svc.cluster.local. 10.244.1.7
```{{copy}}

Evidence · Next decision  

Only local address fails · Read the cache Pod’s events and logs on w2. Confirm its interface, listen address and upstream configuration.  

Local and VIP fail · In iptables mode the cache may listen on both. Compare with the direct endpoint before blaming the Service proxy.  

All fail on w2 · Check J3 for node routing, J13 for policy and J12 for UDP versus TCP. Probe from the same labels and namespace.  

**03   Follow the actual Pod on w2**

```bash
alias k=kubectl
k -n kube-system describe pod CACHE_POD
k -n kube-system logs CACHE_POD --previous --tail=40
```{{copy}}

Substitute the observed name. Use current logs if the container never restarted. For a failed cache rollout fix the reported mount, config or binding error, wait for the DaemonSet and retry through the default resolver.

**Check Pod DNS policy and the peer subdomain**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  dnsPolicy: ClusterFirst
  hostname: db-0
  subdomain: peers
```

</details>

Terminal help: `startexam help J29`
