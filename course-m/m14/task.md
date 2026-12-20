## m14 · Timed case 14

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Make fast the only default StorageClass. Both fast and slow exist. Grow the fast-class shop/orders claim from 5Gi to 8Gi. Preserve the original claim, data and PV. Expansion is supported.

Evidence exercise only. Write your plan on this playground. Do not run host or storage changes here.
Use an existing CSI training environment or plan this case on paper. Initially slow is the sole default, fast allows volume expansion, and shop/orders uses fast. The current 5Gi filesystem is mounted at /data on shop/orders-0. The driver supports online filesystem growth. Capture both UIDs and verify a known data marker first. Never change default classes on a shared cluster for this exercise.

**Question**

Give the new sole default class, target claim size and in-Pod command to check mounted capacity

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/m14.answer`

Select **Check** after solving. For details run `verifyexam m14`. Read the prompt again with `cat ~/m14.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

See M14 for the prerequisites. Cases 12 and 14 use evidence in the playground. Use the manual key to score each case.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the default-class annotations on every class and preserve existing names. Multiple defaults can select the newest class for a new claim. Verify exactly one default after the change.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `default`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/m14.answer`

```plain
fast 8Gi df -h /data
```{{copy}}

**14   Change the default and grow the claim**

The example assumes slow is the only former default. Check the actual default names before annotating. Confirm the existing claim’s class supports expansion.

```bash
kubectl get storageclass
kubectl -n shop get pvc orders -o wide
kubectl get sc fast -o yaml
kubectl annotate sc fast storageclass.kubernetes.io/is-default-class=true \
  --overwrite
kubectl annotate sc slow storageclass.kubernetes.io/is-default-class=false \
  --overwrite
kubectl get sc
kubectl -n shop patch pvc orders --type=merge \
  -p '{"spec":{"resources":{"requests":{"storage":"8Gi"}}}}'
kubectl -n shop describe pvc orders
```{{copy}}

**Check the requested and observed values separately**

```bash
alias k=kubectl
k -n shop get pvc orders -o wide
k -n shop get pvc orders -o jsonpath='{.spec.resources.requests.storage}'
echo
kubectl -n shop describe pvc orders
kubectl -n shop exec orders-0 -- df -h /data
```{{copy}}

Use the actual consuming Pod and mount path. The final command assumes the existing volume is a mounted filesystem. A raw block device needs a different size check.

Observed state · What to do  

Request 8Gi, status 5Gi · Read the resize events. Check the actual class and the external resizer.  

FileSystemResizePending · Check the consumer, node expansion support and the storage driver’s remount requirements.  

Status 8Gi, file size unchanged · Confirm the exact mount path and inspect kubelet and CSI node plugin events before declaring success.  

Different PV name · Stop. Verify whether another operation replaced the claim and whether the original data is still attached.  

Check the original PV identity, status capacity and mounted filesystem. A new default applies to class selection. It does not move the existing claim.

**Inspect the StorageClass binding and expansion settings**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
kind: StorageClass
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

</details>

Terminal help: `startexam help m14`
