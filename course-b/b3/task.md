## B3 · Clients lose access by name

From drill/probe, restore access by name to kubernetes.default.svc.cluster.local. Keep the original client and Service. Investigate the failure before editing. Work only on the dedicated kind cluster.

Restore the original lookup path. Verify the result from drill/probe. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam B3`. Read the prompt again with `cat ~/B3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Trace the request from the original client and compare the destination with the running backends.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the client’s nameserver and locate that exact Service. A Ready resolver with no selected addresses cannot receive normal queries. Compare an explicit resolver Pod query with the default path after repair.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `EndpointSlices`.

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

</details>

Terminal help: `startexam help B3`
