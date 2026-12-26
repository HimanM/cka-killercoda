Deployment `db` in namespace `db-lab` cannot start because PersistentVolumeClaim `db-data` stays `Pending`.

- Repair PersistentVolumeClaim `db-data` so it binds using the cluster default StorageClass.
- Verify Deployment `db` reaches `1` `Ready` replica without replacing the Deployment.

Select **Check** when finished.

<details><summary>Tip</summary>

Check the PVC status, events, and available StorageClasses; storageClassName on an existing PVC is immutable.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A Pending PersistentVolumeClaim blocks any Pod mounting it from scheduling. Because storageClassName is immutable once created, inspect the claim events and available StorageClasses, then recreate the claim using the default class.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `storageClassName`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect the Pending claim and available StorageClasses**

```bash
kubectl -n db-lab describe pvc db-data
kubectl -n db-lab get pvc db-data -o yaml
kubectl get storageclass
```{{copy}}

`db-data` requests `storageClassName: nonexistent-fast`, which does not exist. Because `storageClassName` is immutable, recreate the PVC without it (or with the default StorageClass name).

**Corrected PersistentVolumeClaim manifest**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: db-data
  namespace: db-lab
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 64Mi
```{{copy}}

**02   Recreate the PVC and verify the database Pod becomes Ready**

```bash
kubectl -n db-lab delete pvc db-data
kubectl apply -f db-data.yaml
kubectl -n db-lab rollout status deploy/db
kubectl -n db-lab get pvc,pods
```{{copy}}

</details>

Terminal help: startexam help T39
