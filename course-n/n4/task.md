## N4 · Diagnose CoreDNS by scope

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

From tools/probe, a BusyBox Pod, api fails to resolve. The backend is in shop. Determine whether to change the caller, DNS policy or CoreDNS.

**Question**

Shortest namespace-qualified name that works from tools with the standard search path

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N4.answer`

Select **Check** after solving. For details run `verifyexam N4`. Read the prompt again with `cat ~/N4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A node-local resolver may use a link-local address. A policy selecting only CoreDNS Pods may miss that path. Test from the real workload after a policy change.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the client search suffix and resolver address. Compare the short name with a fully qualified name from the same Pod, then repeat from another node. A scope-specific failure narrows the component to investigate.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `resolv.conf`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N4.answer`

```plain
api.shop
```{{copy}}

**Ask three distinct questions**

```bash
kubectl -n tools exec probe -- cat /etc/resolv.conf
kubectl -n tools exec probe -- nslookup kubernetes.default
kubectl -n tools exec probe -- nslookup api.shop
kubectl -n tools exec probe -- nslookup api.shop.svc.cluster.local.
```{{copy}}

A short name searches the caller’s namespace first. The last example assumes the default cluster domain. Read the actual search suffix. If api.shop works, configure the caller to use that name. A final dot makes the full name absolute.

**If all cluster lookups time out**

```bash
kubectl -n kube-system get svc kube-dns
kubectl -n kube-system get endpointslice \
  -l kubernetes.io/service-name=kube-dns
kubectl -n kube-system get pods -l k8s-app=kube-dns -o wide
kubectl -n kube-system logs -l k8s-app=kube-dns --tail=40
kubectl -n kube-system get cm coredns -o yaml
kubectl -n tools get networkpolicy
```{{copy}}

Answer · Interpretation  

NXDOMAIN · The resolver replied. Verify spelling, namespace, domain and whether the Service exists.  

Timeout · Check the nameserver actually used by the Pod, routing, DNS endpoints and policy.  

SERVFAIL · Inspect CoreDNS logs, API permissions, plugin configuration and upstream reachability.  

**Worked answer**

Only api failed. The Service and DNS are healthy. Change the application’s URL to http://api.shop and retest an HTTP request, then leave the DNS deployment untouched.

A node-local resolver may use a link-local address. A policy selecting only CoreDNS Pods may miss that path. Test from the real workload after a policy change.

**Check Pod DNS policy and the peer subdomain**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  dnsPolicy: ClusterFirst
  hostname: db-0
  subdomain: peers
```

</details>

Terminal help: `startexam help N4`
