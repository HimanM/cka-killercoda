## J11 · CoreDNS is stuck in a forwarding loop

After changing the resolver on w2, its CoreDNS instance enters CrashLoopBackOff. Previous logs contain plugin/loop. Other workloads still show the kube-dns Service as their nameserver.

Recover the looping CoreDNS deployment. A working Corefile is available in ~/fault/Corefile. Restart CoreDNS after repair. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam J11`. Read the prompt again with `cat ~/J11.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect previous logs and remove the forwarding loop.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl -n kube-system logs -l k8s-app=kube-dns --previous
cat ~/fault/Corefile
kubectl -n kube-system edit cm coredns
kubectl -n kube-system rollout restart deploy/coredns
```{{copy}}

Restore the supplied forward directive in the ConfigMap.

</details>

Terminal help: `startexam help J11`
