## W2 · Deliver configuration without leaks

Set MODE=prod from a ConfigMap and API_TOKEN from a file-backed Secret in container app of shop/checkout. Rotate the configuration later without printing the token.

Use ~/token instead of /opt/lab/token. Create settings and api-key. Check the initial prod state before rotating.

Select **Check** after solving. For details run `verifyexam W2`. Read the prompt again with `cat ~/W2.txt`. Verify runtime behavior separately.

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

Assume /opt/lab/token contains the exact bytes required, without an unwanted trailing newline. Restrict file access and use the named input key. Avoid embedding credentials in shell history.

```bash
kubectl -n shop create configmap settings --from-literal=MODE=prod
kubectl -n shop create secret generic api-key \
  --from-file=API_TOKEN=/opt/lab/token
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

Terminal help: `startexam help W2`
