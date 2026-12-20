## L21a · Keep the correct disk and class

Repair 37   /   A replacement PVC has the original name but remains Pending against a Released, Retain volume.

Rebind Released Retain volume exam-reports to shop/reports. Preserve the PV identity and data. Do not mount the training volume.

Select **Check** after solving. For details run `verifyexam L21a`. Read the prompt again with `cat ~/L21a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare old and current claim UIDs before clearing the stale reference.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the reclaim policy and claimRef UID before any change. A Released volume can still refer to the old claim. Preserve the underlying disk and verify the new binding points to the original volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Retain`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl get pv exam-reports -o yaml
kubectl -n shop get pvc reports -o yaml
kubectl patch pv exam-reports --type=merge -p '{"spec":{"claimRef":null}}'
```{{copy}}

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

Terminal help: `startexam help L21a`
