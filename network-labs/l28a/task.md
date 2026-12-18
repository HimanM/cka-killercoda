## L28a · ClusterIP and NodePort fail separately

Network 08   /   Every backend accepts direct requests. The Service IP fails from clients on w2 only.

Restore kube-proxy placement. Prove drill/probe can reach the new Service site on port 80. Leave the application intact. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L28a`. Read the prompt again with `cat ~/L28a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the DaemonSet scheduling constraints on the affected node.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl -n kube-system edit ds kube-proxy
kubectl -n kube-system rollout status ds/kube-proxy
kubectl -n drill exec probe -- wget -O- http://site/
```{{copy}}

Remove the injected drill.invalid/pool or kubernetes.io/hostname constraint. Keep the operating system selector.

</details>

Terminal help: `startexam help L28a`
