## L32a · Internal names stop resolving

From drill/probe, restore access by name to kubernetes.default.svc.cluster.local. Keep the original client and Service. Investigate before making changes.

Restore the original lookup path without replacing the cluster. Verify a fresh lookup from the affected client. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L32a`. Read the prompt again with `cat ~/L32a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Trace the request from the original client and compare the destination with the running backends.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the previous container log before restarting. Trace the upstream resolver back to its destination. If forwarded queries return to the same listener, correct the upstream path and confirm stable restarts and fresh lookups.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **customizing DNS service**. Choose [Customizing DNS Service](https://kubernetes.io/docs/tasks/administer-cluster/dns-custom-nameservers/), then use Ctrl+F for `forward`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



**Collect a baseline**

```bash
kubectl -n drill exec probe -- cat /etc/resolv.conf
kubectl -n kube-system get svc,pods,endpointslice -o wide
```{{copy}}

Look for restarting servers. The previous log can identify the last failing configuration. Compare it with the supplied working file.

```bash
kubectl -n kube-system logs -l k8s-app=kube-dns --previous
cat ~/fault/Corefile
kubectl -n kube-system edit cm coredns
kubectl -n kube-system rollout restart deploy/coredns
kubectl -n kube-system rollout status deploy/coredns
kubectl -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local.
```{{copy}}

Restore the supplied forward directive in the ConfigMap.

**Inspect the Corefile inside the CoreDNS ConfigMap**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
data:
  Corefile: |
    .:53 {
        errors
        kubernetes cluster.local
        forward . /etc/resolv.conf
        loop
        reload
    }
```

</details>

Terminal help: `startexam help L32a`
