Build the static storage stack in namespace `vault`:
- Create StorageClass `cka-manual` (`kubernetes.io/no-provisioner`, `Immediate` binding, `Retain` reclaim policy, `allowVolumeExpansion: true`).
- Create a `1Gi` `ReadWriteOnce` `Retain` PersistentVolume `cka-disk` in StorageClass `cka-manual` using `hostPath` `/var/local/cka-disk` (`DirectoryOrCreate`).
- Create a `512Mi` `ReadWriteOnce` PersistentVolumeClaim `disk` in namespace `vault` using StorageClass `cka-manual`.
- Run Pod `reader` in namespace `vault` scheduled to the hostname in `~/worker.txt`, with container `app` (`busybox:1.36`) mounting claim `disk` as volume `files` at `/data`, and copy `~/value.txt` to `/data/record`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use hostPath only on the designated worker. The same path on another node can contain entirely different data.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A static class names a matching policy. The PV supplies real storage. Match the claim’s class, capacity and mode and keep the consumer on the correct host.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **volumes**. Choose [Volumes](https://kubernetes.io/docs/concepts/storage/volumes/), then use Ctrl+F for `hostPath`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Prepare the class and static disk**

**disk.yaml**

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata: {name: cka-manual}
provisioner: kubernetes.io/no-provisioner
volumeBindingMode: Immediate
reclaimPolicy: Retain
allowVolumeExpansion: true
---
apiVersion: v1
kind: PersistentVolume
metadata: {name: cka-disk}
spec:
  storageClassName: cka-manual
  capacity: {storage: 1Gi}
  accessModes: [ReadWriteOnce]
  persistentVolumeReclaimPolicy: Retain
  hostPath:
    path: /var/local/cka-disk
    type: DirectoryOrCreate
```{{copy}}

```bash
kubectl apply -f disk.yaml
kubectl get pv cka-disk
cat ~/worker.txt
```{{copy}}

The class flag permits requests but cannot give a hostPath volume a resize driver. Resizing requires a CSI driver that supports volume expansion. Set the PV’s policy explicitly because it is statically created.

**02   Claim the disk and select the worker**

Replace WORKER below with the single hostname from worker.txt. The claim can bind before a consumer exists because this class uses Immediate.

**reader.yaml**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata: {name: disk, namespace: vault}
spec:
  storageClassName: cka-manual
  accessModes: [ReadWriteOnce]
  resources:
    requests: {storage: 512Mi}
---
apiVersion: v1
kind: Pod
metadata: {name: reader, namespace: vault}
spec:
  nodeSelector: {kubernetes.io/hostname: WORKER}
  containers:
    - name: app
      image: busybox:1.36
      command: [sleep, "3600"]
      volumeMounts:
        - {name: files, mountPath: /data}
  volumes:
    - name: files
      persistentVolumeClaim: {claimName: disk}
```{{copy}}

```bash
kubectl apply -f reader.yaml
kubectl -n vault get pvc disk
kubectl -n vault wait pod/reader --for=condition=Ready --timeout=120s
kubectl -n vault cp ~/value.txt reader:/data/record
kubectl -n vault exec reader -- cat /data/record
```{{copy}}

The claim receives the whole matching PV. Compare the recorded value with the source file. A Running Pod alone does not prove that the intended volume holds it.

</details>

Terminal help: startexam help S14
