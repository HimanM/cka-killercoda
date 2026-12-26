Restore Pod `reader` in namespace `vault` using existing PersistentVolume `cka-vault`.
- Replace only the empty, never-bound claim `backup` in namespace `vault` with a classless `1Gi` `ReadWriteOnce` claim for `cka-vault`.
- Recreate Pod `reader` in namespace `vault` with container `app` (`busybox:1.36`) mounting volume `files` at `/data` from claim `backup`, preserving the original record.

Select **Check** when finished.

<details><summary>Tip</summary>

The consumer and the binder can fail independently. Read both sets of events before deleting an empty claim.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A Pod references an exact claim name in its namespace. Binding then requires the requested access mode to be offered by the selected volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `ReadWriteOnce`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Compare names and access modes**

```bash
kubectl -n vault describe pod reader
kubectl -n vault describe pvc backup
kubectl get pv cka-vault -o yaml
kubectl -n vault get pod reader -o yaml > reader.yaml
vi reader.yaml
```{{copy}}

The Pod asks for backups, while the available claim is backup. Correct claimName in the saved file. Remove status and generated metadata. The old claim requests ReadWriteMany from a ReadWriteOnce disk. Confirm it is unused and Pending and the PV is Available.

**backup.yaml**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata: {name: backup, namespace: vault}
spec:
  storageClassName: ""
  volumeName: cka-vault
  accessModes: [ReadWriteOnce]
  resources:
    requests: {storage: 1Gi}
```{{copy}}

**02   Reconnect the consumer**

```bash
kubectl -n vault delete pod reader
kubectl -n vault delete pvc backup
kubectl apply -f backup.yaml
kubectl apply -f reader.yaml
kubectl -n vault wait pod/reader --for=condition=Ready --timeout=120s
kubectl -n vault exec reader -- cat /data/record
```{{copy}}

Check the original record. Recreating a previously bound claim can destroy data when Delete applies. The explicit permission here is limited to the empty `Pending` claim.

</details>

Terminal help: startexam help S17
