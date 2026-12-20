## J33 · The inventory client reports an outage

Orders stopped working by name from client in lookup. Restore orders.lookup.svc.cluster.local and kubernetes.default.svc.cluster.local, then prove the orders HTTP response is ok. Keep the client and Services. Work only in lookup. Leave kube-system alone.

Select **Check** after solving. For details run `verifyexam J33`. Read the prompt again with `cat ~/J33.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Test one known endpoint by address and name. Compare an unrelated name before deciding which component to change.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the requested suffix with the zone handled by the kubernetes plugin. Check whether queries arrive before changing the configuration. Preserve unrelated directives and retest more than one name.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **customizing DNS service**. Choose [Customizing DNS Service](https://kubernetes.io/docs/tasks/administer-cluster/dns-custom-nameservers/), then use Ctrl+F for `Corefile`.

**Worked solution**

**01   Separate HTTP from name resolution**

```bash
kubectl -n lookup get pods,svc,endpointslice -o wide
kubectl -n lookup exec client -- cat /etc/resolv.conf
kubectl -n lookup exec client -- wget -T 3 -O- http://ORDERS_IP/
kubectl -n lookup exec client -- nslookup orders.lookup.svc.cluster.local.
kubectl -n lookup exec client -- nslookup kubernetes.default.svc.cluster.local.
```{{copy}}

Replace ORDERS_IP with the Service IP. A direct answer of ok proves a working HTTP path. Two failed fully qualified lookups rule out a short-name search suffix as the only problem. Compare the nameserver address with the Services in lookup.

**02   Follow the resolver’s requests**

```bash
kubectl -n lookup get endpointslice -l kubernetes.io/service-name=kube-dns
kubectl -n lookup logs deploy/coredns --tail=25
kubectl -n lookup get cm coredns -o yaml
```{{copy}}

The resolver has an endpoint and receives the questions. In Corefile the kubernetes plugin serves old.local. The queries belong to cluster.local. Restarting this configuration unchanged would reproduce the failure.

**03   Repair the zone and reload the private resolver**

```bash
kubectl -n lookup edit cm coredns
```{{copy}}

Under data.Corefile, change only old.local to cluster.local on the kubernetes line. Preserve the reverse zones, port, braces, logging and reload directive. The expected line inside the Corefile is shown below.

kubernetes cluster.local in-addr.arpa ip6.arpa

This line belongs in the configuration file. The following commands restart only the private resolver and wait for readiness.

```bash
kubectl -n lookup rollout restart deploy/coredns
kubectl -n lookup rollout status deploy/coredns
kubectl -n lookup get svc orders
kubectl -n lookup exec client -- nslookup orders.lookup.svc.cluster.local.
kubectl -n lookup exec client -- nslookup kubernetes.default.svc.cluster.local.
kubectl -n lookup exec client -- wget -T 3 -O- http://orders.lookup.svc.cluster.local/
```{{copy}}

Check that the orders answer matches its live ClusterIP. The second query confirms the corrected zone covers another namespace. The final body must be ok. These tests distinguish a general repair from a single hard-coded record.

</details>

Terminal help: `startexam help J33`
