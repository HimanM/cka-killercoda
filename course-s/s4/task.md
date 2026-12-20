## S4 · Expand a claim and diagnose Pending

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Grow shop/orders from 5Gi to 8Gi without replacing it. A second claim stays Pending. Explain what each status means and when a consumer is needed.

**Question**

Target capacity and binding mode requiring a scheduled consumer

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/S4.answer`

Select **Check** after solving. For details run `verifyexam S4`. Read the prompt again with `cat ~/S4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Edit the PVC request to expand. Editing PV capacity first can make the controller think the resize is complete. Kubernetes does not support shrinking a volume this way.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the StorageClass expansion setting and PVC conditions. Increase the claim request and inspect the controller or filesystem resize status. Editing the PV capacity directly can bypass provisioning.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `expanding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/S4.answer`

```plain
8Gi WaitForFirstConsumer
```{{copy}}

**Check capability, then edit the request**

```bash
kubectl -n shop get pvc orders -o yaml
kubectl get sc fast -o yaml
kubectl -n shop describe pvc orders
kubectl -n shop patch pvc orders --type=merge \
  -p '{"spec":{"resources":{"requests":{"storage":"8Gi"}}}}'
kubectl -n shop get pvc orders -o yaml
kubectl -n shop exec orders-0 -- df -h /data
```{{copy}}

This example assumes class fast, expansion enabled, a compatible driver and a filesystem mounted at /data. Compare spec.resources.requests.storage with status.capacity.storage. Inspect events and the filesystem separately. Some drivers need a supported remount or Pod restart.

**Classify a second unresolved claim**

Evidence · Worked next step  

WaitForFirstConsumer · Create or inspect the consuming Pod. Let the scheduler choose a node through affinity or nodeSelector. Direct nodeName can bypass the required selection.  

No matching volumes · Compare class including an empty value, access modes, volumeMode, size, selectors and existing reservations.  

ProvisioningFailed · Check the named provisioner, quota, topology and CSI controller logs.  

Bound, Pod Pending · Inspect scheduling and PV node affinity. A local volume may pin the workload to one unavailable node.  

FailedAttachVolume · Check existing attachments and CSI controller events. Avoid forcing a second writer.  

**Recognize volume lifetimes**

emptyDir lives with the Pod. hostPath exposes a path on a specific node. A persistent claim outlives its consuming Pod. A local PV expresses node affinity and requires the matching storage to exist on that node.

Edit the PVC request to expand. Editing PV capacity first can make the controller think the resize is complete. Kubernetes does not support shrinking a volume this way.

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

Terminal help: `startexam help S4`
