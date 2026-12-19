## T16 · When a Deployment has zero ready Pods

Native two-node lab. Recover the two web replicas in cka-proof. Keep the image and the HTTP readiness probe. The application serves its index on port 8080.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T16`. Read the prompt again with `cat ~/T16.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect readiness events on a Running Pod.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n cka-proof get deploy,rs,pod
kubectl -n cka-proof describe pod -l app=web
kubectl -n cka-proof edit deploy web
kubectl -n cka-proof rollout status deploy/web
```{{copy}}

Change readinessProbe.httpGet.path from /bad to / and keep port 8080.

</details>

Terminal help: `startexam help T16`
