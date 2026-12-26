Expand PersistentVolumeClaim `data` in namespace `vault` from `32Mi` to `64Mi` while preserving the original PVC, bound PersistentVolume, and running Pod `reader`.
- Wait for both the PVC and PV to report the new capacity, then save the original `/data/record` from the mounted volume to `~/record.txt`.

Select **Check** when finished.

<details><summary>Tip</summary>

The lab installs a CSI driver and resizer for volume expansion; the reported capacity reflects the simulated volume size rather than a physical disk quota.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect the StorageClass and driver before requesting more capacity. A changed request, a larger PV and updated PVC status are three different observations.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `allowVolumeExpansion`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Confirm that expansion is supported**

```bash
kubectl -n vault get pvc data -o wide
kubectl get sc cka-grow -o yaml
kubectl get pv
kubectl -n vault exec reader -- cat /data/record
```{{copy}}

The claim must already be Bound. Confirm allowVolumeExpansion and the hostpath.csi.k8s.io driver. The initial record belongs to this session. Keep its consumer mounted.

**02   Change only the request**

```bash
kubectl -n vault patch pvc data --type=merge \
  -p '{"spec":{"resources":{"requests":{"storage":"64Mi"}}}}'
kubectl -n vault describe pvc data
kubectl -n vault wait pvc/data \
  --for=jsonpath='{.status.capacity.storage}'=64Mi --timeout=180s
kubectl get pv
kubectl -n vault exec reader -- cat /data/record > ~/record.txt
cat ~/record.txt
```{{copy}}

Inspect Events and Conditions if the request is accepted but capacity stays unchanged. A pending filesystem resize needs a driver and node capable of completing it. Do not edit PV capacity manually. The grader checks the original identities, data and reported capacities.

**Updated request**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  resources:
    requests:
      storage: 64Mi
```

</details>

Terminal help: startexam help S15
