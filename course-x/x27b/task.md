## X27b · Mount a block device or recover a claim

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   A retained 5Gi PV named db-old cannot bind to a replacement claim. The new PVC requests 8Gi. The former claim is gone. The application only requires 5Gi.

**Question**

Give the maximum compatible request and reclaim policy that protects this volume

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X27b.answer`

Select **Check** after solving. For details run `verifyexam X27b`. Read the prompt again with `cat ~/X27b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A Bound claim proves the control plane paired two objects. Verify the device or expected application files from a real consumer before declaring recovery complete.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the reclaim policy and claimRef UID before any change. A Released volume can still refer to the old claim. Preserve the underlying disk and verify the new binding points to the original volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Retain`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X27b.answer`

```plain
5Gi Retain
```{{copy}}

**Answer B   Resolve the size mismatch first**

```bash
alias k=kubectl
k get pv db-old -o yaml
k -n data describe pvc db-storage
k -n data get pvc db-storage -o wide
```{{copy}}

A 5Gi PV cannot satisfy an 8Gi request. Prepare the 5Gi prebound manifest in S3. If the replacement claim already exists, verify it is unbound, unused and authorized for replacement before recreating it. Preserve the original disk. Check the reservation, volumeMode and class, then match the new claim UID.

A Bound claim proves the control plane paired two objects. Verify the device or expected application files from a real consumer before declaring recovery complete.

**Check the bound claim before touching the volume**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  persistentVolumeReclaimPolicy: Retain
  claimRef:
    namespace: shop
    name: data
status:
  phase: Bound
```

</details>

Terminal help: `startexam help X27b`
