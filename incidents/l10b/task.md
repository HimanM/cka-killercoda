## L10b · Binding failure or mount failure

Repair 16   /   The claim is Bound. The container remains in ContainerCreating with FailedMount.

Restore the missing config volume source in shop. Make the reports Pod read prod from /config/mode. Preserve the bound PVC and its mount.

Select **Check** after solving. For details run `verifyexam L10b`. Read the prompt again with `cat ~/L10b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Describe the waiting Pod to identify the missing source.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the current phase and binding UID before treating an old event as current. Then inspect the consumer’s mount events. A Bound claim cannot supply a separate missing ConfigMap or Secret.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Bound`.

**Worked solution**

```bash
kubectl -n shop describe pod reports
kubectl -n shop create cm reports-config --from-literal=mode=prod
kubectl -n shop exec reports -- cat /config/mode
```{{copy}}

</details>

Terminal help: `startexam help L10b`
