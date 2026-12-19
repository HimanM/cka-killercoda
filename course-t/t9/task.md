## T9 · Separate scheduler and controller faults

Native two-node lab. The Deployment has no ReplicaSet. Recover Deployment lost with three replicas in cka-proof without recreating the workload. Inspect /root/cka-recovery.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T9`. Read the prompt again with `cat ~/T9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Identify which controller last made progress.

</details>

<details><summary>Solution and commands</summary>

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
