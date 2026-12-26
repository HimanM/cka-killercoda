Classless PersistentVolumeClaim `ledger` and Pod `reader` already exist in namespace `vault`.
- Create a `1Gi` local filesystem PersistentVolume named `cka-ledger` with `ReadWriteOnce` and `Retain` using the worker hostname and directory in `~/disk.txt`, with `nodeAffinity` restricting it to that worker.
- Preserve PersistentVolumeClaim `ledger` and Pod `reader`, and confirm `/data/record` is readable.

Select **Check** when finished.

<details><summary>Tip</summary>

The local path is on the worker. A Kubernetes node name and the value of its hostname label can differ. Use the supplied label value for affinity.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

The claim identifies a specific volume. Match class, capacity and access mode, then match the path on the worker to its hostname label. A successful mount proves that placement and storage agree.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `nodeAffinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Read the binding constraints**

```bash
cat ~/disk.txt
kubectl get nodes -L kubernetes.io/hostname
kubectl -n vault get pvc ledger -o yaml
```{{copy}}

The claim already names cka-ledger. Replace DISK_PATH and WORKER_HOSTNAME with the values after the equals signs in disk.txt. A local PV records the disk location and requires node affinity.

**ledger-pv.yaml**

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: cka-ledger
spec:
  capacity: {storage: 1Gi}
  volumeMode: Filesystem
  accessModes: [ReadWriteOnce]
  persistentVolumeReclaimPolicy: Retain
  storageClassName: ""
  local:
    path: DISK_PATH
  nodeAffinity:
    required:
      nodeSelectorTerms:
        - matchExpressions:
            - key: kubernetes.io/hostname
              operator: In
              values: [WORKER_HOSTNAME]
```{{copy}}

```bash
kubectl apply -f ledger-pv.yaml
kubectl -n vault wait pod/reader --for=condition=Ready --timeout=150s
kubectl -n vault get pod reader -o wide
kubectl -n vault exec reader -- cat /data/record
```{{copy}}

A Bound claim proves allocation. Verify the Pod landed on the correct worker and can read the original file.

</details>

Terminal help: startexam help S11
