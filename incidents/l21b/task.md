StorageClasses `fast` and `slow` are both marked default. Set `fast` as the sole default StorageClass while preserving StorageClass `slow` and keeping the bound PersistentVolumeClaim `history` in namespace `drill` attached to PersistentVolume `history`.

Use cluster context `kind-exam` (environment file `~/fault/env`) on single node `exam-control-plane`. Do not delete StorageClass `slow` or recreate PersistentVolumeClaim `history`.

Select **Check** when finished.

<details><summary>Tip</summary>

List all default annotations. Preserve the classes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the default-class annotations on every class and preserve existing names. Multiple defaults can select the newest class for a new claim. Verify exactly one default after the change.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `default`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
kubectl get sc
kubectl annotate sc slow storageclass.kubernetes.io/is-default-class=false --overwrite
kubectl annotate sc standard storageclass.kubernetes.io/is-default-class=false --overwrite
```{{copy}}

Skip standard if it does not exist. Leave fast as the only default.

**Inspect the StorageClass binding and expansion settings**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
kind: StorageClass
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

</details>

Terminal help: startexam help L21b
