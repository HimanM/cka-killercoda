**Written checkpoint.** No cluster resources are provisioned.

The PersistentVolume backing PersistentVolumeClaim `invoices` in namespace `data` uses reclaim policy `Delete`. Ensure that existing disk is retained before any later claim removal.

### Question

Give the PV spec field and replacement value

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X26b.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Retain preserves a storage asset after release. It cannot protect against application writes or disk failure. A backup still needs a separate recovery test.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the reclaim policy and claimRef UID before any change. A Released volume can still refer to the old claim. Preserve the underlying disk and verify the new binding points to the original volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Retain`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X26b.answer`

```plain
persistentVolumeReclaimPolicy Retain
```{{copy}}

**Modify the existing PV**

```bash
alias k=kubectl
k -n data get pvc invoices -o wide
k get pv invoice-disk -o yaml
k patch pv invoice-disk --type=merge \
  -p '{"spec":{"persistentVolumeReclaimPolicy":"Retain"}}'
k get pv invoice-disk
```{{copy}}

Use the actual volume name from the claim. Check that the claim is still Bound and RECLAIM POLICY is Retain. Changing a StorageClass will not retroactively rewrite existing PV policies.

Retain preserves a storage asset after release. It cannot protect against application writes or disk failure. A backup still needs a separate recovery test.

**Check the bound claim before touching the volume**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  persistentVolumeReclaimPolicy: Retain
  claimRef:
    namespace: shop
    name: data
status:
  phase: Bound
```

</details>

Terminal help: startexam help X26b
