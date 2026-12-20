## L30b · Policy scope and leftover Flannel state

Network 18   /   A planned migration removed the Flannel DaemonSet. New sandbox errors still mention flannel.

Restore the missing Flannel agent with ~/fault/flannel.yaml. Create another BusyBox Pod named fresh in drill and verify DNS from it. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L30b`. Read the prompt again with `cat ~/L30b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check node readiness and the Flannel DaemonSet.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the selected CNI configuration, node agent and plugin binaries before making a change. Existing sandboxes may survive an agent outage. A new Pod obtaining an address and resolving a name is stronger evidence.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

**Worked solution**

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

Terminal help: `startexam help L30b`
