## L7a · Read the host before changing the node

Native two-node lab. Worker w2 is node01. Use ssh node01. Restore the original worker, a renewing lease and cka-proof/waiting. Keep the worker registration and data intact.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam L7a`. Read the prompt again with `cat ~/L7a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check the lease and inspect both worker services before choosing one.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare two Lease renewal times and the node conditions. A stale heartbeat and a SchedulingDisabled flag have different causes. After repair verify fresh renewal and whether a new Pod can be assigned.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **leases**. Choose [Leases](https://kubernetes.io/docs/concepts/architecture/leases/), then use Ctrl+F for `Node heartbeats`.

**Worked solution**

```bash
kubectl get nodes
kubectl -n kube-node-lease get lease node01 -o yaml
ssh node01
systemctl is-active kubelet containerd
journalctl -u kubelet -n 12 --no-pager
systemctl start kubelet
exit
kubectl wait node/node01 --for=condition=Ready --timeout=120s
kubectl -n kube-node-lease get lease node01 -o yaml
kubectl -n cka-proof get pod waiting -o wide
```{{copy}}

Compare renewTime before and after. A cached Ready condition alone is weak evidence. Allow the worker time to pull the test image.

</details>

Terminal help: `startexam help L7a`
