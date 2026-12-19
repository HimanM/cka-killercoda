## X1a · A worker stops accepting Pods

Native two-node lab. Node01 is cordoned. Return node01 to service without deleting the waiting Pod in cka-proof.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam X1a`. Read the prompt again with `cat ~/X1a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect the Ready condition before uncordoning.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl describe node node01
kubectl uncordon node01
kubectl -n cka-proof get pod waiting -o wide
```{{copy}}

The scheduler must be able to place a new workload on the recovered node.

</details>

Terminal help: `startexam help X1a`
