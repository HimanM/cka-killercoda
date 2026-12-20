## T9 · Separate scheduler and controller faults

Native two-node lab. The Deployment has no ReplicaSet. Recover Deployment lost with three replicas in cka-proof without recreating the workload. Inspect /root/cka-recovery.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T9`. Read the prompt again with `cat ~/T9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Identify which controller last made progress.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare desired replicas with actual Pods. No new Pods suggests a controller problem. Existing unbound Pods point toward scheduling. Verify a fresh scheduling decision after restoring the responsible component.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `Control Plane nodes`.

**Worked solution**

```bash
kubectl -n cka-proof get deploy,rs,pod -o wide
crictl ps -a --name kube-controller-manager
ls /root/cka-recovery
mv -n /root/cka-recovery/kube-controller-manager.yaml /etc/kubernetes/manifests/
kubectl -n cka-proof get deploy,rs,pod -o wide
```{{copy}}

Wait for normal reconciliation. Check the existing workload and confirm the local process returned.

</details>

Terminal help: `startexam help T9`
