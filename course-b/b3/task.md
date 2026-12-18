## B3 · DNS fails while the servers are healthy

The isolated cluster passed its first DNS test. The probe now times out resolving kubernetes.default. Preserve the existing DNS Service address and both DNS transports. Restore discovery without replacing CoreDNS.

Restore DNS selection in kube-system. Keep the original Service and test resolution from drill/probe. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam B3`. Read the prompt again with `cat ~/B3.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help B3`
