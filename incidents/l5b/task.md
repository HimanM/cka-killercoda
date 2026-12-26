From Pod `probe` in namespace `drill`, name resolution for `kubernetes.default.svc.cluster.local` fails while direct access to the API server address works. Restore cluster DNS resolution while keeping Pod `probe` and the existing `kube-dns` Service intact.

Use cluster context `kind-exam` (environment file `~/fault/env`) on single node `exam-control-plane`. Investigate the cluster DNS Service and its backing endpoints before making changes, and verify lookups from Pod `probe`.

Select **Check** when finished.

<details><summary>Tip</summary>

Trace the request from the original client and compare the destination with the running backends.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the client’s nameserver and locate that exact Service. A Ready resolver with no selected addresses cannot receive normal queries. Compare an explicit resolver Pod query with the default path after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



**Collect a baseline**

```bash
kubectl -n drill exec probe -- cat /etc/resolv.conf
kubectl -n kube-system get svc,pods,endpointslice -o wide
```{{copy}}

If the servers are Ready but the Service has no destinations, compare the selector with the Pod labels before editing.

```bash
kubectl -n kube-system edit svc kube-dns
kubectl -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local
```{{copy}}

Set spec.selector.k8s-app to kube-dns.

**Check Pod DNS policy and the peer subdomain**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  dnsPolicy: ClusterFirst
  hostname: db-0
  subdomain: peers
```

</details>

Terminal help: startexam help L5b
