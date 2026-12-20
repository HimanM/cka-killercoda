## X1a · A worker stops accepting Pods

Native two-node lab. Node01 is cordoned. Return node01 to service without deleting the waiting Pod in cka-proof.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam X1a`. Read the prompt again with `cat ~/X1a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the Ready condition before uncordoning.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare two Lease renewal times and the node conditions. A stale heartbeat and a SchedulingDisabled flag have different causes. After repair verify fresh renewal and whether a new Pod can be assigned.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **leases**. Choose [Leases](https://kubernetes.io/docs/concepts/architecture/leases/), then use Ctrl+F for `Node heartbeats`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl describe node node01
kubectl uncordon node01
kubectl -n cka-proof get pod waiting -o wide
```{{copy}}

The scheduler must be able to place a new workload on the recovered node.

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

Terminal help: `startexam help X1a`
