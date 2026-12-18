## L5b · Namespace failure or DNS outage

Repair 09   /   Every namespace times out. kube-dns exists, yet its EndpointSlices have no ready servers.

Restore DNS selection in kube-system. Keep the original Service and test resolution from drill/probe. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L5b`. Read the prompt again with `cat ~/L5b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the DNS Service selector to CoreDNS labels.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl -n kube-system edit svc kube-dns
kubectl -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local
```{{copy}}

Set spec.selector.k8s-app to kube-dns.

</details>

Terminal help: `startexam help L5b`
