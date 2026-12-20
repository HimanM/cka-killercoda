## T16 · When a Deployment has zero ready Pods

Native two-node lab. Recover the two web replicas in cka-proof. Keep the image and the HTTP readiness probe. The application serves its index on port 8080.

Use the machines and files in this session. Inspect the current state before making changes.

Select **Check** after solving. For details run `verifyexam T16`. Read the prompt again with `cat ~/T16.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Inspect readiness events on a Running Pod.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Use Events to distinguish image pull, scheduling, volume setup and probe failures. Each prevents readiness at a different stage. Check the next replacement Pod instead of relying on an old warning.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug pods**. Choose [Debug Pods](https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/), then use Ctrl+F for `Pending`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n cka-proof get deploy,rs,pod
kubectl -n cka-proof describe pod -l app=web
kubectl -n cka-proof edit deploy web
kubectl -n cka-proof rollout status deploy/web
```{{copy}}

Change readinessProbe.httpGet.path from /bad to / and keep port 8080.

**Find the failed container before reading previous logs**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  containerStatuses:
    - name: api
      restartCount: 4
      lastState:
        terminated:
          reason: Error
          exitCode: 1
```

</details>

Terminal help: `startexam help T16`
