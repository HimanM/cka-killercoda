**Written checkpoint.** No cluster resources are provisioned.

Two Pods (`probe-a` and `probe-b`) in namespace `tools` share the same labels and policies, yet only `probe-b` on worker `node01` cannot resolve `web.shop`, while the application IP works from both and `CoreDNS` replicas are `Ready`.
- Identify the first differing DNS hop.

### Question

The file listing resolvers in a Pod and the conventional DNS Service in kube-system

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J29.answer`.

Select **Check** when finished.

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

Only local address fails · Read the cache Pod’s events and logs on node01. Confirm its interface, listen address and upstream configuration.  

Local and VIP fail · In iptables mode the cache may listen on both. Compare with the direct endpoint before blaming the Service proxy.  

All fail on node01 · Check node routing, NetworkPolicy isolation, and UDP versus TCP reachability. Probe from the same labels and namespace.  

**03   Follow the actual Pod on node01**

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

Terminal help: startexam help J29
