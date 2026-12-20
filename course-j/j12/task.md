## J12 · SERVFAIL, NXDOMAIN or an empty answer?

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A user reports that DNS is broken. The DNS server replies immediately. Work out why the answer differs between a normal Service, a headless Service and a misspelled name.

**Question**

What DNS code indicates a nonexistent name? Which code indicates a server failure?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J12.answer`

Select **Check** after solving. For details run `verifyexam J12`. Read the prompt again with `cat ~/J12.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the observed identity. Restore missing list and watch permissions from the matching add-on manifest and verify its binding. Never give CoreDNS cluster-admin to repair discovery.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Distinguish a timeout from a negative answer. Inspect the Service type, ready endpoints and publishNotReadyAddresses. A headless Service can lack an address answer while its API object exists.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **DNS services pods**. Choose [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/), then use Ctrl+F for `headless`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J12.answer`

```plain
NXDOMAIN SERVFAIL
```{{copy}}

**Record the query and return code**

```bash
alias k=kubectl
k -n tools exec dnsutils -- dig api.shop.svc.cluster.local. A
k -n tools exec dnsutils -- dig peers.shop.svc.cluster.local. A
k -n tools exec dnsutils -- dig +tcp api.shop.svc.cluster.local. A
k -n shop get svc api peers -o wide
k -n shop get endpointslices -l kubernetes.io/service-name=peers -o yaml
```{{copy}}

Use a client that includes dig and the real cluster domain. Check AAAA in an IPv6 cluster. Compare the status and answer section with the Service type.

Observation · Worked interpretation  

NOERROR, one VIP · A normal single-stack ClusterIP Service can resolve even when no backend is ready. Continue with J6.  

Missing headless records · Check clusterIP None, endpoint addresses and readiness. Inspect publishNotReadyAddresses and the CoreDNS configuration before assuming this is a DNS outage.  

NXDOMAIN only for api · A short name from tools searches tools. Check api.shop and the exact name. Negative caching can delay a successful retry.  

SERVFAIL across namespaces · Read the DNS logs. If watches are forbidden, test the actual ServiceAccount’s permissions below.  

**Repair only a confirmed watch failure**

```bash
alias k=kubectl
k -n kube-system get deploy coredns \
  -o jsonpath='{.spec.template.spec.serviceAccountName}{"\n"}'
k auth can-i list services -A --as="system:serviceaccount:kube-system:coredns"
k auth can-i watch endpointslices.discovery.k8s.io -A \
  --as="system:serviceaccount:kube-system:coredns"
k describe clusterrole system:coredns
```{{copy}}

Use the observed identity. Restore missing list and watch permissions from the matching add-on manifest and verify its binding. Never give CoreDNS cluster-admin to repair discovery.

**Check Pod DNS policy and the peer subdomain**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  dnsPolicy: ClusterFirst
  hostname: db-0
  subdomain: peers
```

</details>

Terminal help: `startexam help J12`
