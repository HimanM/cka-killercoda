A `1Gi` local PersistentVolume named `cka-cache` already exists.
- Create non-default StorageClass `cka-wait` with provisioner `kubernetes.io/no-provisioner`, `WaitForFirstConsumer` binding, and reclaim policy `Retain`.
- Create a `512Mi` `ReadWriteOnce` PersistentVolumeClaim named `cache` in namespace `vault` using StorageClass `cka-wait`.
- Keep the existing Pod `reader` in namespace `vault` and confirm it can read `/data/record`.

Select **Check** when finished.

<details><summary>Tip</summary>

The class is cluster-scoped. A local volume needs a compatible node as well as a matching claim. Check the actual consumer before diagnosing a Pending claim.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Delayed binding lets the scheduler account for a local volume’s node affinity. A matching storage class links an existing disk to an eligible request. The provisioner determines whether new disks can appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `WaitForFirstConsumer`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Compare the prepared volume and consumer**

```bash
kubectl get pv cka-cache -o yaml
kubectl -n vault describe pod reader
```{{copy}}

The volume already declares cka-wait. The reader references cache in its own namespace. The scheduler must consider volume node affinity and Pod placement together. A static class does not create disks.

**cache.yaml**

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: cka-wait
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: WaitForFirstConsumer
reclaimPolicy: Retain
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata: {name: cache, namespace: vault}
spec:
  storageClassName: cka-wait
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 512Mi
```{{copy}}

```bash
kubectl apply -f cache.yaml
kubectl -n vault wait pod/reader --for=condition=Ready --timeout=150s
kubectl -n vault get pvc cache
kubectl -n vault exec reader -- cat /data/record
```{{copy}}

A 512Mi request can bind the entire 1Gi PV. The class reclaim policy applies to dynamically provisioned volumes. Inspect the reclaim policy on a pre-existing PV separately.

</details>

Terminal help: startexam help S10
