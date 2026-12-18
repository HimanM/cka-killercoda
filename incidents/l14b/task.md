## L14b · Stale values after a rollout

Repair 22   /   The ConfigMap contains MODE=prod but the process still prints dev.

Reconcile shop/web with its ConfigMap without hardcoding MODE. Verify prod inside the running Pod.

Select **Check** after solving. For details run `verifyexam L14b`. Read the prompt again with `cat ~/L14b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Environment variables are read during container startup.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop rollout restart deploy/web
kubectl -n shop rollout status deploy/web
kubectl -n shop exec deploy/web -- printenv MODE
```{{copy}}

</details>

Terminal help: `startexam help L14b`
