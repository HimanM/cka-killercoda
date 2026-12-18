## m8 · Timed case 08

Rebind Released PV db-old to data/db-storage. The old claim is gone. The 5Gi archive-class volume has Retain and ReadWriteOnce. Preserve the disk and its files.

Only the binding is graded. Do not mount the dummy disk. Wait for Released. The example.invalid CSI driver is fictional. Never mount this PV. Check binding only and describe data checks separately.

Select **Check** after solving. For details run `verifyexam m8`. Read the prompt again with `cat ~/m8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If you cannot identify the next check after a few minutes, flag the task. Record the specific command you want to run on return.

</details>

<details><summary>Solution and commands</summary>

**08   Rebind the retained asset**

Verify Released, Retain, old UID, backup, backend and no attachments or competing claims. Create the replacement before removing the stale reservation.

```bash
kubectl get pv db-old -o yaml
```{{copy}}

**recover.yaml**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata: {name: db-storage, namespace: data}
spec:
  storageClassName: archive
  volumeName: db-old
  accessModes:
    - ReadWriteOnce
  resources:
    requests: {storage: 5Gi}
```{{copy}}

```bash
alias k=kubectl
k apply -f recover.yaml
kubectl patch pv db-old --type=merge -p '{"spec":{"claimRef":null}}'
kubectl -n data get pvc db-storage -o wide
kubectl get pv db-old -o jsonpath='{.spec.claimRef.uid}{"\n"}'
kubectl -n data get pvc db-storage -o jsonpath='{.metadata.uid}{"\n"}'
```{{copy}}

Match both UIDs. S8 covers old events. Inspect the original files on a real lab disk.

</details>

Terminal help: `startexam help m8`
