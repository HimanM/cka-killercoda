## S8 · A Bound claim still shows FailedBinding

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The data team reports a FailedBinding event on db-storage. The claim now says Bound. Determine whether to patch again. Use the isolated binding exercise from the timed-paper folder or read the observations below.

**Question**

The new UID matches both sides and both objects are Bound. Patch again? Give yes/no then the PV spec field holding the UID in dot notation

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/S8.answer`

Select **Check** after solving. For details run `verifyexam S8`. Read the prompt again with `cat ~/S8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The included PV has a fictional CSI driver. It demonstrates the real binding controller without attaching a disk. Never attach the fixture to a workload or claim that the exercise proved file recovery.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the current phase and binding UID before treating an old event as current. Then inspect the consumer’s mount events. A Bound claim cannot supply a separate missing ConfigMap or Secret.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Bound`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/S8.answer`

```plain
no claimRef.uid
```{{copy}}

**01   Compare current state and event history**

```bash
alias k=kubectl
k -n data describe pvc db-storage
k get pv db-old -o wide
k -n data get pvc db-storage -o yaml
k -n data get events --sort-by=.metadata.creationTimestamp
```{{copy}}

Observed sequence · What the binder knew  

Released, Pending · The former claim was gone. The retained volume still carried its old claimRef, so the controller reported a conflict.  

Available, Pending · After the verified stale reference was cleared, the volume was available. The next claim reconciliation had yet to run.  

Bound, Bound · The new claim had reconciled. The earlier warning was still visible in describe.  

**02   Compare identities before taking action**

```bash
alias k=kubectl
k get pv db-old -o jsonpath='{.metadata.uid}{"\n"}'
k get pv db-old -o jsonpath='{.spec.csi.volumeHandle}{"\n"}'
k get pv db-old -o jsonpath='{.spec.claimRef.uid}{"\n"}'
k -n data get pvc db-storage -o jsonpath='{.metadata.uid}{"\n"}'
k -n data get pvc db-storage -o jsonpath='{.spec.volumeName}{"\n"}'
```{{copy}}

Compare the PV UID and backend handle to the original inventory. Compare the third output with the fourth. They must identify the same claim. The last answer should be db-old. Use the actual source field on a non-CSI volume.

**03   Decide what remains**

In the lab, the PV UID remained fd674d5f… and both claim identifiers began 9e7c6823. Both resources were Bound. Leave the reservation in place. In a real recovery, verify the contents using an approved read-only inspection before restarting the database.

The included PV has a fictional CSI driver. It demonstrates the real binding controller without attaching a disk. Never attach the fixture to a workload or claim that the exercise proved file recovery.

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

Terminal help: `startexam help S8`
