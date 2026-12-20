## S7 · Access modes, reclaim policy and data

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Choose a volume for several readers, one node with several writers, or exactly one writer Pod. Then explain how deleting the claim affects data.

**Question**

Access mode abbreviations for many readers, one node with writers and a single writer Pod

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/S7.answer`

Select **Check** after solving. For details run `verifyexam S7`. Read the prompt again with `cat ~/S7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A Bound claim proves the control-plane binding. Confirm the correct volume is mounted and check a known data marker before resuming writes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the reclaim policy and claimRef UID before any change. A Released volume can still refer to the old claim. Preserve the underlying disk and verify the new binding points to the original volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Retain`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/S7.answer`

```plain
ROX RWO RWOP
```{{copy}}

Mode · Operational meaning  

ReadWriteOnce · The volume can be mounted read-write on one node. More than one Pod on that node can use it.  

ReadOnlyMany · Multiple nodes may mount it read-only when supported. Use a read-only container mount where required.  

ReadWriteMany · Many nodes can mount it read-write on a compatible backend. Application-level coordination is still necessary.  

ReadWriteOncePod · Restricts use to a single Pod across the cluster. Requires a compatible CSI volume and supporting components.  

**01   Check compatibility before creating a claim**

```bash
alias k=kubectl
k get storageclass
k get csidriver
k get pv -o wide
k -n data describe pvc orders
```{{copy}}

Compare requested capacity, access modes, storage class, volumeMode and node affinity. Filesystem volumes use volumeMounts. Raw Block volumes use volumeDevices. A selector can preclude dynamic provisioning. A local PV retains node constraints even after prebinding.

**02   Predict the result of deletion**

Policy · Before you change anything  

Retain · A released disk remains available for manual recovery after identity and safety checks. The stale claim reference protects it from accidental reuse.  

Delete · A supporting provisioner can remove both PV and backing storage. Verify backups and policy before deleting any claim.  

Recycle · A legacy, deprecated mechanism with limited support. Use a supported provisioner and an explicit lifecycle plan.  

**03   Confirm use from inside the workload**

```bash
alias k=kubectl
k -n data get pods -o wide
k -n data exec report -- df -h /data
k -n data exec report -- ls -la /data
```{{copy}}

A Bound claim proves the control-plane binding. Confirm the correct volume is mounted and check a known data marker before resuming writes.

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

Terminal help: `startexam help S7`
