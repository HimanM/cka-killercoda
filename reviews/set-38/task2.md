## S5 · Build a local PV with node affinity

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Supply the archive volume used in S2 on worker w2. A 10Gi disk is already mounted at /mnt/archive. Preserve data after claim deletion. Do not create a dynamic storage class.

**Question**

Local PV path, mandatory topology field under spec and required reclaim policy

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/S5.answer`

Select **Check** after solving. For details run `verifyexam S5`. Read the prompt again with `cat ~/S5.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The capacity field describes a real storage asset. It does not create a disk or enforce a quota on an arbitrary folder. Node affinity keeps a local volume tied to the correct machine.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the volume’s node affinity with the consumer’s placement constraints. Delayed binding needs a schedulable consumer. A forced nodeName bypasses the scheduler that selects the volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `WaitForFirstConsumer`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/S5.answer`

```plain
/mnt/archive nodeAffinity Retain
```{{copy}}

**archive.yaml**

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: archive
spec:
  capacity:
    storage: 10Gi
  accessModes:
    - ReadWriteOnce
  persistentVolumeReclaimPolicy: Retain
  storageClassName: ""
  local:
    path: /mnt/archive
  nodeAffinity:
    required:
      nodeSelectorTerms:
        - matchExpressions:
            - key: kubernetes.io/hostname
              operator: In
              values:
                - w2
```{{copy}}

**Verify binding and placement separately**

```bash
kubectl get nodes -L kubernetes.io/hostname
kubectl apply -f archive.yaml
kubectl apply -f history.yaml
kubectl get pv archive
kubectl -n shop get pvc history -o wide
kubectl -n shop get pod reader -o wide
```{{copy}}

The binder in the isolated lab reported Bound for shop/history. The claim requested 8Gi and showed capacity 10Gi because it bound to the entire PV. The Pod could not run without a matching node. On a full cluster verify the worker’s actual hostname label, mount, permissions and expected file.

The capacity field describes a real storage asset. It does not create a disk or enforce a quota on an arbitrary folder. Node affinity keeps a local volume tied to the correct machine.

</details>

Terminal help: `startexam help S5`
