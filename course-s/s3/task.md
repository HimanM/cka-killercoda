PersistentVolume `db-old` is `Released` with reclaim policy `Retain` after its former claim was deleted, and no other workload is using the disk.
- Reclaim and bind `db-old` to a `5Gi` `ReadWriteOnce` PersistentVolumeClaim named `db-storage` in namespace `data` using StorageClass `archive` so its original files are preserved.

Create PersistentVolumeClaim `db-storage` in namespace `data` and verify it binds to `db-old`; do not mount the volume.

Select **Check** when finished.

<details><summary>Tip</summary>

Never clear claimRef on a volume still in use. A Bound volume calls for investigating the owner. A Delete policy can remove the storage asset when its claim is removed.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the reclaim policy and claimRef UID before any change. A Released volume can still refer to the old claim. Preserve the underlying disk and verify the new binding points to the original volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Retain`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Confirm ownership before making it available**

```bash
kubectl get pv db-old -o yaml
kubectl get pvc -A
kubectl get volumeattachments
kubectl get pv db-old -o yaml > /tmp/db-old.before.yaml
```{{copy}}

Record the backend identity, old claim UID, class, volume mode, capacity and access modes. Confirm the former claim is gone and the data is authorized for the replacement. Back up the backend. The YAML export contains metadata only.

**Prepare the replacement first**

For this exercise the PV is a 5Gi Filesystem volume in class archive with ReadWriteOnce access. Create a PVC that names this PV before releasing the old reservation. Check that no other claim can race for it.

**recover.yaml**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: db-storage
  namespace: data
spec:
  storageClassName: archive
  volumeName: db-old
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 5Gi
```{{copy}}

```bash
kubectl apply -f recover.yaml
kubectl patch pv db-old --type=merge -p '{"spec":{"claimRef":null}}'
kubectl -n data get pvc db-storage -o wide
kubectl get pv db-old -o yaml
```{{copy}}

Verify the new claim UID matches spec.claimRef.uid, the PVC is Bound to db-old and the original disk identifier is unchanged. Confirm an expected file through a safe mount before restarting the database.

Never clear claimRef on a volume still in use. A Bound volume calls for investigating the owner. A Delete policy can remove the storage asset when its claim is removed.

</details>

Terminal help: startexam help S3
