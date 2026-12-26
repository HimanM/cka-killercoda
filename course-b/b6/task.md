On cluster context `kind-exam` (environment file `~/fault/env`), existing Pods continue running, but Pod `waiting` in namespace `drill` remains `Pending` with no node assigned. Restore the missing scheduler from its displaced manifest in `/root` inside `exam-control-plane` without manually assigning the Pod.

This single-node `kind` cluster runs only `exam-control-plane` in context `kind-exam` (environment file `~/fault/env`). Recover scheduling from the displaced manifest in `/root` inside `exam-control-plane` so Pod `waiting` in namespace `drill` schedules normally.

Select **Check** when finished.

<details><summary>Tip</summary>

Check for a running scheduler and a manifest in the watched path.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare desired replicas with actual Pods. No new Pods suggests a controller problem. Existing unbound Pods point toward scheduling. Verify a fresh scheduling decision after restoring the responsible component.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `Control Plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Source `~/fault/env` and confirm context `kind-exam` first.

```bash
docker exec -it exam-control-plane bash
mv /root/kube-scheduler.yaml /etc/kubernetes/manifests/
exit
kubectl -n drill get pods -o wide
```{{copy}}

**Read the holder and heartbeat in a Lease**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
kind: Lease
metadata:
  name: node01
  namespace: kube-node-lease
spec:
  holderIdentity: node01
  renewTime: "2026-12-20T09:10:00Z"
```

</details>

Terminal help: startexam help B6
