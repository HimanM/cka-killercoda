**Written checkpoint.** No cluster resources are provisioned.

In namespace `catalog`, one client resolves a Service name directly while another discovers named ports via `SRV` records.
- Determine the `SRV` query owner name for headless Service `peers` and explain what changes when its backing Pod is unready.

### Question

Named port is http over TCP. Give the owner name for the peers SRV query in catalog, cluster domain cluster.local

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J31.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

With early publication enabled in the lab, the endpoint’s A and SRV records returned while the Pod was still unready. DNS can help peers discover one another before startup completes. Keep readiness protection on normal client traffic.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare a named Service port with the endpoint port. SRV includes a port and target whereas an address record supplies only an IP. A headless Service can publish individual backend names.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **DNS services pods**. Choose [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/), then use Ctrl+F for `SRV`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J31.answer`

```plain
_http._tcp.peers.catalog.svc.cluster.local
```{{copy}}

**01   Ask for the Service port name and protocol**

Use a Pod containing dig. BusyBox nslookup builds differ in the query types they support. Replace the cluster domain if necessary.

```bash
alias k=kubectl
k -n catalog get svc books peers -o yaml
k -n tools exec dnsutils -- dig +short SRV \
  _http._tcp.books.catalog.svc.cluster.local.
k -n tools exec dnsutils -- dig +short SRV \
  _http._tcp.peers.catalog.svc.cluster.local.
```{{copy}}

**02   Read the answers from the Ready case**

**response excerpt**

```plain
0 100 80 books.catalog.svc.cluster.local.
0 100 80 shelf.peers.catalog.svc.cluster.local.
```{{copy}}

The fields are priority, weight, port and target. The normal Service names its virtual frontend. The headless Service names the individual backend. The named Service port is http. Asking for _web because the container port is web confuses the two layers.

**03   Investigate publication during startup**

```bash
alias k=kubectl
k -n catalog get pod shelf
k -n catalog get svc peers -o yaml
k -n catalog get endpointslice -l kubernetes.io/service-name=peers -o yaml
```{{copy}}

For an independent disposable experiment with an unready backend, enable early peer publication only when that is the requirement. Restore the original setting after observing the result.

```bash
alias k=kubectl
k -n catalog patch svc peers -p '{"spec":{"publishNotReadyAddresses":true}}'
k -n tools exec probe -- nslookup shelf.peers.catalog.svc.cluster.local.
k -n catalog patch svc peers -p '{"spec":{"publishNotReadyAddresses":false}}'
```{{copy}}

With early publication enabled in the lab, the endpoint’s A and SRV records returned while the Pod was still unready. DNS can help peers discover one another before startup completes. Keep readiness protection on normal client traffic.

**Check Pod DNS policy and the peer subdomain**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  dnsPolicy: ClusterFirst
  hostname: db-0
  subdomain: peers
```

</details>

Terminal help: startexam help J31
