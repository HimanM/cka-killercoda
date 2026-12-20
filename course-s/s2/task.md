## S2 · Bind an existing volume and mount it

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

An Available PV named archive has 10Gi, ReadWriteOnce, Filesystem and no storage class. Bind it to shop/history without provisioning a new disk. Mount it at /history in a reader Pod.

**Question**

Which PVC spec key explicitly selects the PV and what is its value here?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/S2.answer`

Select **Check** after solving. For details run `verifyexam S2`. Read the prompt again with `cat ~/S2.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help S2`
