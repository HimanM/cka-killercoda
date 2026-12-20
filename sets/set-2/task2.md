## q7 · Application repair

Change mode ConfigMap key MODE to prod. Inject only that key as MODE into the nginx container of Deployment web via configMapKeyRef. No literal values. Verify the new environment.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

Select **Check** after solving. For details run `verifyexam q7`. Read the prompt again with `cat ~/q7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 2. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace the exact key into the container’s environment or mounted path. Existing process environments do not refresh after a ConfigMap edit. Check the value in the replacement container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configmaps**. Choose [Configure a Pod to Use a ConfigMap](https://kubernetes.io/docs/tasks/configure-pod-container/configure-pod-configmap/), then use Ctrl+F for `configMapKeyRef`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Answer B2   Generate the key reference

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

Terminal help: `startexam help q7`
