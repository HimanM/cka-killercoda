## B1 · Install the first Pod network

The new exam cluster has no primary CNI. Restore ordinary Pod networking using the supplied Flannel manifest. Leave the outer host network unchanged. Verify a new Pod IP and a working DNS lookup.

Install the supplied ~/fault/flannel.yaml and confirm Pod networking and DNS from drill/probe. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam B1`. Read the prompt again with `cat ~/B1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check node readiness and the Flannel DaemonSet.

</details>

<details><summary>Solution and commands</summary>

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl apply -f ~/fault/flannel.yaml
kubectl -n kube-flannel rollout status ds/kube-flannel-ds
kubectl -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local
```{{copy}}

</details>

Terminal help: `startexam help B1`
