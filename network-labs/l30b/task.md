The Flannel DaemonSet `kube-flannel-ds` in namespace `kube-flannel` is missing. Restore it using `~/fault/flannel.yaml`, create a new BusyBox Pod named `fresh` in namespace `drill`, and verify cluster DNS resolution from Pod `fresh`.

Use cluster context `kind-exam` (environment file `~/fault/env`) on single node `exam-control-plane`. Keep Pod `probe` in namespace `drill` intact.

Select **Check** when finished.

<details><summary>Tip</summary>

Check node readiness and the Flannel DaemonSet.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the selected CNI configuration, node agent and plugin binaries before making a change. Existing sandboxes may survive an agent outage. A new Pod obtaining an address and resolving a name is stronger evidence.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **network plugins**. Choose [Network Plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/), then use Ctrl+F for `CNI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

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

**Read node networking evidence alongside CNI logs**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  podCIDR: 10.244.1.0/24
status:
  conditions:
    - type: Ready
      status: "False"
      reason: KubeletNotReady
```

</details>

Terminal help: startexam help L30b
