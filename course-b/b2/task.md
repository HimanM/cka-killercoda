## B2 · Recover a removed Flannel agent

A maintenance action removed the node networking DaemonSet after a successful baseline. Existing traffic may still work. Recover the missing component from the supplied manifest without rebuilding the cluster.

Restore the missing Flannel agent with ~/fault/flannel.yaml. Create another BusyBox Pod named fresh in drill and verify DNS from it. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam B2`. Read the prompt again with `cat ~/B2.txt`. Verify runtime behavior separately.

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


```bash
kubectl -n drill run fresh --image=busybox:1.36 --restart=Never -- sleep 3600
kubectl -n drill exec fresh -- nslookup kubernetes.default.svc.cluster.local
```{{copy}}

</details>

Terminal help: `startexam help B2`
