In namespace `lookup`, Pod `client` times out when resolving Service `orders` by name:
- Restore name resolution for `orders.lookup.svc.cluster.local` and `kubernetes.default.svc.cluster.local` from `client`.
- Verify that an HTTP request from `client` to `orders.lookup.svc.cluster.local` returns `ok`.
- Keep Pod `client` and both Services intact.

Work only within namespace `lookup`; do not modify `kube-system`.

Select **Check** when finished.

<details><summary>Tip</summary>

Check whether the request reaches a server. The state of a Deployment alone does not show which destination the client is using.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the client’s nameserver and locate that exact Service. A Ready resolver with no selected addresses cannot receive normal queries. Compare an explicit resolver Pod query with the default path after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Trace the failed call**

```bash
kubectl -n lookup exec client -- cat /etc/resolv.conf
kubectl -n lookup exec client -- nslookup orders.lookup.svc.cluster.local.
kubectl -n lookup get svc,endpointslice,pods -o wide
kubectl -n lookup get pods --show-labels
kubectl -n lookup describe svc kube-dns
```{{copy}}

Match nameserver to the Service IP. Despite a Ready resolver, the DNS Service has no endpoint addresses. Compare app=legacy on the Service with app=coredns on the Pod. Test the resolver directly by substituting the current Pod IP below.

```bash
kubectl -n lookup exec client -- nslookup orders.lookup.svc.cluster.local. DNS_POD_IP
```{{copy}}

An answer from the Pod confirms that it serves the name. Repair the Service selection before considering a server configuration change.

**02   Restore the original traffic path**

```bash
kubectl -n lookup set selector svc/kube-dns app=coredns
kubectl -n lookup get endpointslice -l kubernetes.io/service-name=kube-dns
kubectl -n lookup exec client -- nslookup orders.lookup.svc.cluster.local.
kubectl -n lookup exec client -- nslookup kubernetes.default.svc.cluster.local.
kubectl -n lookup exec client -- wget -T 3 -O- http://orders.lookup.svc.cluster.local/
```{{copy}}

The resolver Pod IP must appear in the slice. Repeat both queries without naming a DNS server. This tests the Service that the application actually uses.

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

Terminal help: startexam help J34
