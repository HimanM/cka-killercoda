## J30 · Why an existing Service returns NXDOMAIN

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A developer sees books in the API but receives NXDOMAIN for its exact name. Another cluster returns a virtual IP for the same setup. Determine whether the first cluster has lost its DNS records or deliberately hides empty Services.

**Question**

CoreDNS kubernetes plugin option returning NXDOMAIN for Services with no ready endpoints

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J30.answer`

Select **Check** after solving. For details run `verifyexam J30`. Read the prompt again with `cat ~/J30.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A timeout means no timely answer. NXDOMAIN is an answer. Compare the exact queried name, Service type, endpoint readiness and active plugin configuration before restarting DNS.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Distinguish a timeout from a negative answer. Inspect the Service type, ready endpoints and publishNotReadyAddresses. A headless Service can lack an address answer while its API object exists.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **DNS services pods**. Choose [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/), then use Ctrl+F for `headless`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J30.answer`

```plain
ignore empty_service
```{{copy}}

**01   Verify the zone, Service and ready addresses**

```bash
alias k=kubectl
k -n tools exec probe -- cat /etc/resolv.conf
k -n tools exec probe -- nslookup books.catalog.svc.cluster.local.
k -n catalog get svc books peers -o wide
k -n catalog get endpointslice -l kubernetes.io/service-name=books -o yaml
k -n kube-system get cm coredns -o yaml
```{{copy}}

Look inside the kubernetes block for ignore empty_service. Check any imported configuration. This option can return NXDOMAIN when a Service lacks ready endpoint addresses, allowing a client to continue through its search list.

**02   Compare two real CoreDNS 1.14.6 configurations**

The lab used N27 and N28 with the same Kubernetes API, one resolver per configuration and direct absolute-name queries. Each result agreed over UDP and TCP.

A record and state · Default plugin   /   with ignore empty_service  

books, no endpoint · 10.96.26.199   /   NXDOMAIN  

books, endpoint unready · 10.96.26.199   /   NXDOMAIN  

books, endpoint ready · 10.96.26.199   /   10.96.26.199  

peers, endpoint unready · NXDOMAIN   /   NXDOMAIN  

peers, endpoint ready · 10.244.2.8   /   10.244.2.8  

Misspelled Service · NXDOMAIN   /   NXDOMAIN  

**03   Repair the observed cause**

For books, match the selector to the Pod and verify its readiness probe. If the intended rule hides empty Services, restore the missing ready endpoint. Repeat the original lookup after cache expiry and test the listener. Keep the DNS configuration unchanged.

A timeout means no timely answer. NXDOMAIN is an answer. Compare the exact queried name, Service type, endpoint readiness and active plugin configuration before restarting DNS.

**Check Pod DNS policy and the peer subdomain**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  dnsPolicy: ClusterFirst
  hostname: db-0
  subdomain: peers
```

</details>

Terminal help: `startexam help J30`
