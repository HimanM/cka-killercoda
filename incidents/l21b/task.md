## L21b · Keep the correct disk and class

Repair 38   /   Two classes are marked default. Future claims must use fast. A bound claim must keep its existing storage.

Set fast as the only default StorageClass. Preserve slow and the original bound drill/history claim and volume. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam L21b`. Read the prompt again with `cat ~/L21b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

List all default annotations. Preserve the classes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the default-class annotations on every class and preserve existing names. Multiple defaults can select the newest class for a new claim. Verify exactly one default after the change.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `default`.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl get sc
kubectl annotate sc slow storageclass.kubernetes.io/is-default-class=false --overwrite
kubectl annotate sc standard storageclass.kubernetes.io/is-default-class=false --overwrite
```{{copy}}

Skip standard if it does not exist. Leave fast as the only default.

</details>

Terminal help: `startexam help L21b`
