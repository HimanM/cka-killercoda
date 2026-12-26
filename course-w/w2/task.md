Configure container `app` in Deployment `checkout` in namespace `shop` with environment variables from a `ConfigMap` and a `Secret`:
- Create `ConfigMap` `settings` in namespace `shop` with key `MODE` set to `prod`, and map it to environment variable `MODE`.
- Create `Secret` `api-key` in namespace `shop` with key `API_TOKEN` populated from `~/token`, and map it to environment variable `API_TOKEN`.
- Use individual `configMapKeyRef` and `secretKeyRef` references rather than `envFrom`.

File `~/token` is provided on disk. Verify `MODE` is `prod` in the running Pod without printing the Secret value.

Select **Check** when finished.

<details><summary>Tip</summary>

Environment values are captured at process start. Normal projected file mounts can update after a delay, but subPath mounts do not. Verify only non-sensitive output. Base64 encoding supplies no secrecy.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace the exact key into the container’s environment or mounted path. Existing process environments do not refresh after a ConfigMap edit. Check the value in the replacement container.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **configmaps**. Choose [Configure a Pod to Use a ConfigMap](https://kubernetes.io/docs/tasks/configure-pod-container/configure-pod-configmap/), then use Ctrl+F for `configMapKeyRef`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Create narrowly scoped inputs**

Setup creates ~/token with the exact bytes and no trailing newline. Restrict file access and use the named input key. Avoid embedding credentials in shell history.

```bash
kubectl -n shop create configmap settings --from-literal=MODE=prod
kubectl -n shop create secret generic api-key \
  --from-file=API_TOKEN=$HOME/token
kubectl -n shop set env deploy/checkout -c app --from=configmap/settings
kubectl -n shop set env deploy/checkout -c app --from=secret/api-key
kubectl -n shop rollout status deploy/checkout
```{{copy}}

**Understand the resulting references**

**container fragment**

```yaml
env:
  - name: MODE
    valueFrom:
      configMapKeyRef:
        name: settings
        key: MODE
  - name: API_TOKEN
    valueFrom:
      secretKeyRef:
        name: api-key
        key: API_TOKEN
```{{copy}}

**Update the environment**

```bash
kubectl -n shop patch cm settings --type=merge \
  -p '{"data":{"MODE":"maintenance"}}'
kubectl -n shop rollout restart deploy/checkout
kubectl -n shop rollout status deploy/checkout
kubectl -n shop exec deploy/checkout -c app -- printenv MODE
```{{copy}}

Environment values are captured at process start. Normal projected file mounts can update after a delay, but subPath mounts do not. Verify only non-sensitive output. Base64 encoding supplies no secrecy.

</details>

Terminal help: startexam help W2
