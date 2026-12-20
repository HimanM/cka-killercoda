## X12b · CNI, CRI or CSI on the same node?

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   Another Pod has a working sandbox but events report that the CSI driver is missing on w2. Other Pods on w2 communicate normally.

**Question**

Which cluster-scoped kind records registered storage drivers on a particular node?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X12b.answer`

Select **Check** after solving. For details run `verifyexam X12b`. Read the prompt again with `cat ~/X12b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

CRI manages containers, CNI sets up Pod networking and CSI connects storage. Read the failing operation in the event before selecting a component.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A successful sandbox narrows the fault away from network initialization. Compare the CSI driver registration on both nodes with the PV driver name before repairing the storage agent.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `CSI`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X12b.answer`

```plain
CSINode
```{{copy}}

**Answer B   Follow the storage plugin**

```bash
alias k=kubectl
k -n data describe pod db-0
k get csidrivers
k get csinode w2 -o yaml
k get ds -A
k get volumeattachments
```{{copy}}

Compare the PV driver with the node’s registered drivers. Repair the node plugin’s image, placement or registration error found in its events. Verify the mount and expected files. A missing CSI driver cannot be fixed by installing a second Pod network.

CRI manages containers, CNI sets up Pod networking and CSI connects storage. Read the failing operation in the event before selecting a component.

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

Terminal help: `startexam help X12b`
