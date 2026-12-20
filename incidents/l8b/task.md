## L8b · Static files and a silent scheduler

Native two-node lab. This lab stages a scheduling outage. Recover Pod waiting in cka-proof without recreating the workload. Inspect /root/cka-recovery.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam L8b`. Read the prompt again with `cat ~/L8b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Identify which controller last made progress.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare desired replicas with actual Pods. No new Pods suggests a controller problem. Existing unbound Pods point toward scheduling. Verify a fresh scheduling decision after restoring the responsible component.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `Control Plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n cka-proof get deploy,rs,pod -o wide
crictl ps -a --name kube-scheduler
ls /root/cka-recovery
mv -n /root/cka-recovery/kube-scheduler.yaml /etc/kubernetes/manifests/
kubectl -n cka-proof get deploy,rs,pod -o wide
```{{copy}}

Wait for normal reconciliation. Check the existing workload and confirm the local process returned.

**Match the API client endpoint and etcd trust files**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
command:
  - kube-apiserver
  - --etcd-servers=https://127.0.0.1:2379
  - --etcd-cafile=/etc/kubernetes/pki/etcd/ca.crt
  - --etcd-certfile=/etc/kubernetes/pki/apiserver-etcd-client.crt
  - --etcd-keyfile=/etc/kubernetes/pki/apiserver-etcd-client.key
```

</details>

Terminal help: `startexam help L8b`
