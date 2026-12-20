## L3b · A failed start and a failed pull

Repair 05   /   An update stalls before a container starts. Decide whether to repair an image tag or registry credentials.

Recover shop/web with nginx:1.27 without adding credentials.

Select **Check** after solving. For details run `verifyexam L3b`. Read the prompt again with `cat ~/L3b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the image pull event.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Use Events to distinguish image pull, scheduling, volume setup and probe failures. Each prevents readiness at a different stage. Check the next replacement Pod instead of relying on an old warning.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug pods**. Choose [Debug Pods](https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/), then use Ctrl+F for `Pending`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop set image deploy/web web=nginx:1.27
kubectl -n shop rollout status deploy/web
```{{copy}}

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

Terminal help: `startexam help L3b`
