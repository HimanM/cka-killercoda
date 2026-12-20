## S1 · Choose a default StorageClass

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The lab provides a CSI driver named disk.lab.example. Create class fast with delayed binding, expansion and Retain. Make it the only default. Existing class slow is currently the default.

**Question**

Binding mode, expansion boolean and reclaim policy for fast

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/S1.answer`

Select **Check** after solving. For details run `verifyexam S1`. Read the prompt again with `cat ~/S1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Apply default-test.yaml and inspect spec.storageClassName. Expect fast. A Pending claim may be normal until a Pod uses it. Omission requests default behavior. An explicit empty string opts out of class selection.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the default-class annotations on every class and preserve existing names. Multiple defaults can select the newest class for a new claim. Verify exactly one default after the change.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `default`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/S1.answer`

```plain
WaitForFirstConsumer true Retain
```{{copy}}

**Choose how and when to provision**

**fast.yaml**

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: fast
provisioner: disk.lab.example
reclaimPolicy: Retain
allowVolumeExpansion: true
volumeBindingMode: WaitForFirstConsumer
```{{copy}}

Replace the illustrative provisioner with the installed driver’s exact name. Some drivers require parameters. Delayed binding allows the scheduler to account for the consuming Pod’s topology before provisioning.

```bash
kubectl get csidrivers
kubectl get storageclass
kubectl apply -f fast.yaml
k annotate storageclass fast storageclass.kubernetes.io/is-default-class=true \
  --overwrite
k annotate storageclass slow storageclass.kubernetes.io/is-default-class=false \
  --overwrite
kubectl get storageclass
```{{copy}}

**Prove the default was used**

**default-test.yaml**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: sample
  namespace: shop
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 2Gi
```{{copy}}

Apply default-test.yaml and inspect spec.storageClassName. Expect fast. A Pending claim may be normal until a Pod uses it. Omission requests default behavior. An explicit empty string opts out of class selection.

</details>

Terminal help: `startexam help S1`
