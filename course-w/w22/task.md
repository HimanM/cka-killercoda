In namespace `studio`, both replicas (`ledger-0` and `ledger-1`) of StatefulSet `ledger` must be resolvable from Pod `client` by their individual DNS names under `peers.studio.svc.cluster.local`. Restore both DNS lookups without replacing StatefulSet `ledger`, Service `peers`, or Pod `ledger-0`.

Select **Check** when finished.

<details><summary>Tip</summary>

An ordinal alone does not create a usable DNS record. Follow the path from a healthy Pod to its published address.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Match serviceName or subdomain to a headless Service, then follow its selector to Ready Pod IPs. Resolve the individual hostname and compare its answer with the Pod address, since a Service-wide lookup can hide a missing record.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **StatefulSets**. Choose [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/), then use Ctrl+F for `stable network`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Compare membership and publication**

```bash
kubectl -n studio get sts ledger -o yaml
kubectl -n studio get pods -o wide --show-labels
kubectl -n studio get svc peers -o yaml
kubectl -n studio get endpointslice -l kubernetes.io/service-name=peers
```{{copy}}

serviceName is peers and clusterIP is None. This is a headless Service. The DNS records need endpoint addresses. Both Pods have app=ledger, but the Service selects app=old. Changing the Pod template would start a rollout and could conflict with its immutable selector.

**02   Restore the selector and check both identities**

```bash
kubectl -n studio set selector svc/peers app=ledger
kubectl -n studio get endpointslice -l kubernetes.io/service-name=peers
kubectl -n studio exec client -- nslookup ledger-0.peers.studio.svc.cluster.local.
kubectl -n studio exec client -- nslookup ledger-1.peers.studio.svc.cluster.local.
```{{copy}}

Each answer should match the corresponding Pod IP. If the slice is populated but the old negative answer persists, wait for the DNS cache to expire and retry before editing anything else.

**Identify the StatefulSet peer Service and rollout boundary**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  serviceName: peers
  replicas: 3
  updateStrategy:
    type: RollingUpdate
    rollingUpdate:
      partition: 2
```

</details>

Terminal help: startexam help W22
