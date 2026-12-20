## L14b · Stale values after a rollout

Repair 22   /   The ConfigMap contains MODE=prod but the process still prints dev.

Reconcile shop/web with its ConfigMap without hardcoding MODE. Verify prod inside the running Pod.

Select **Check** after solving. For details run `verifyexam L14b`. Read the prompt again with `cat ~/L14b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Environment variables are read during container startup.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace the exact key into the container’s environment or mounted path. Existing process environments do not refresh after a ConfigMap edit. Check the value in the replacement container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configmaps**. Choose [Configure a Pod to Use a ConfigMap](https://kubernetes.io/docs/tasks/configure-pod-container/configure-pod-configmap/), then use Ctrl+F for `configMapKeyRef`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop rollout restart deploy/web
kubectl -n shop rollout status deploy/web
kubectl -n shop exec deploy/web -- printenv MODE
```{{copy}}

**Trace an environment variable to its ConfigMap key**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
env:
  - name: MODE
    valueFrom:
      configMapKeyRef:
        name: mode
        key: MODE
```

</details>

Terminal help: `startexam help L14b`
