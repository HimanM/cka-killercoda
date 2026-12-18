## L1b · Why the new replicas cannot fit

Repair 02   /   Three old replicas occupy all three slots. An update permits one extra Pod and zero unavailable. Finish while keeping two healthy replicas.

In shop, finish the web rollout with three updated replicas. Keep the three-slot quota. Allow zero surge and at most one unavailable.

Select **Check** after solving. For details run `verifyexam L1b`. Read the prompt again with `cat ~/L1b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

There is no room for a surge Pod.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop edit deploy web
kubectl -n shop rollout status deploy/web
```{{copy}}

Set strategy.rollingUpdate.maxSurge to 0 and maxUnavailable to 1.

</details>

Terminal help: `startexam help L1b`
