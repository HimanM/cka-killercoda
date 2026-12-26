**Written checkpoint.** No cluster resources are provisioned.

An `Available` PersistentVolume named `archive` has capacity `10Gi`, access mode `ReadWriteOnce`, volumeMode `Filesystem`, and no `storageClassName`. Bind it to PersistentVolumeClaim `history` in namespace `shop` without provisioning a new disk, and mount it at `/history` in a reader Pod.

### Question

Which PVC spec key explicitly selects the PV and what is its value here?

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/S2.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

ReadWriteOnce permits a single node, potentially with multiple Pods. ReadWriteOncePod restricts use to one Pod for supported CSI volumes. A raw block volume uses volumeDevices and devicePath.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Match requested capacity, mode, class and access before binding. An omitted class can acquire the default. Use an explicit empty class when required and verify both sides of the binding.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `volumeName`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/S2.answer`

```plain
volumeName archive
```{{copy}}

**history.yaml**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: history
  namespace: shop
spec:
  volumeName: archive
  storageClassName: ""
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 8Gi
---
apiVersion: v1
kind: Pod
metadata:
  name: reader
  namespace: shop
spec:
  volumes:
    - name: disk
      persistentVolumeClaim:
        claimName: history
  containers:
    - name: reader
      image: busybox:1.36
      command: ["sleep", "3600"]
      volumeMounts:
        - name: disk
          mountPath: /history
          readOnly: true
```{{copy}}

```bash
kubectl apply -f history.yaml
kubectl -n shop get pvc history -o wide
kubectl get pv archive
kubectl -n shop exec reader -- ls -la /history
```{{copy}}

ReadWriteOnce permits a single node, potentially with multiple Pods. ReadWriteOncePod restricts use to one Pod for supported CSI volumes. A raw block volume uses volumeDevices and devicePath.

</details>

Terminal help: startexam help S2
