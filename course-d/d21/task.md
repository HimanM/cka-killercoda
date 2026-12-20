## D21 · Observe a scheduler failover

In placement, record the complete current holder of audit-lock in ~/first-holder. Demonstrate a controlled handoff by replacing only the active audit-scheduler Pod. Restore two available replicas. Keep the original invoice Pod, Lease and default scheduler intact.

Select **Check** after solving. For details run `verifyexam D21`. Read the prompt again with `cat ~/D21.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A Lease contains a holder identity and a timestamp. Read both before acting. A replica count cannot identify the active process.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the complete Lease holder and renewal time twice. Only the holder makes decisions. After failover, expect another identity, continued renewal and no relocation of previously bound Pods.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **multiple schedulers**. Choose [Configure Multiple Schedulers](https://kubernetes.io/docs/tasks/extend-kubernetes/configure-multiple-schedulers/), then use Ctrl+F for `leader election`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Record the full identity before replacing anything**

```bash
kubectl -n placement get lease audit-lock -o yaml
kubectl -n placement get pods -l app=audit-scheduler
kubectl -n placement get lease audit-lock \
  -o jsonpath='{.spec.holderIdentity}' > ~/first-holder
cat ~/first-holder
```{{copy}}

The identity contains the Pod name followed by an underscore and a unique suffix. Keep the full string in the file. Compare the prefix with the two running Pod names. Read the Lease again before deleting anything. Use only the active audit-scheduler Pod name in place of ACTIVE_POD.

**02   Observe the standby taking over**

```bash
kubectl -n placement delete pod ACTIVE_POD
kubectl -n placement get lease audit-lock -w
```{{copy}}

A new identity can take an election interval to appear. Stop the watch with Ctrl+C. Check renewTime twice. The old holder in a stale Lease cannot prove activity.

```bash
kubectl -n placement get lease audit-lock -o yaml
kubectl -n placement rollout status deploy/audit-scheduler
kubectl -n placement get pods -o wide
```{{copy}}

Confirm a new holder, advancing renewal and two scheduler replicas. invoice stays bound. This is a scheduler election, separate from the internal election among etcd voters.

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

Terminal help: `startexam help D21`
