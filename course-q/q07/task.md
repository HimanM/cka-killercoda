**Namespace:** `repair`

Change ConfigMap `mode` key `MODE` to `prod` in namespace `repair`. Inject only that key as `MODE` into container `nginx` of Deployment `web` via `configMapKeyRef`, with no literal values, and verify the new environment.

Keep the original Deployment `web` and client Pods in namespace `repair`. Verify the intended behavior in addition to the object.

Select **Check** when finished.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with `verifyexam cka-mock 2` and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace the exact key into the container’s environment or mounted path. Existing process environments do not refresh after a ConfigMap edit. Check the value in the replacement container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configmaps**. Choose [Configure a Pod to Use a ConfigMap](https://kubernetes.io/docs/tasks/configure-pod-container/configure-pod-configmap/), then use Ctrl+F for `configMapKeyRef`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Generate the key reference

```bash
kubectl -n repair patch cm mode --type=merge -p '{"data":{"MODE":"prod"}}'
kubectl -n repair set env deploy/web -c nginx --from=configmap/mode
kubectl -n repair rollout status deploy/web
kubectl -n repair exec deploy/web -- printenv MODE
```{{copy}}

The supplied ConfigMap contains one key. The command produces a valueFrom reference to that key. Verify prod in the new container. For a multi-key map, select only the required key.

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

Terminal help: startexam help q7
