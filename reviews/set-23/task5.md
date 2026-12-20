## L21a · Keep the correct disk and class

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 37   /   A replacement PVC has the original name but remains Pending against a Released, Retain volume.

**Question**

Name the stale PV spec reference field and identity key within it

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L21a.answer`

Select **Check** after solving. For details run `verifyexam L21a`. Read the prompt again with `cat ~/L21a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the reclaim policy and claimRef UID before any change. A Released volume can still refer to the old claim. Preserve the underlying disk and verify the new binding points to the original volume.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `Retain`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L21a.answer`

```plain
claimRef uid
```{{copy}}

```bash
alias k=kubectl
k get pv db-old -o yaml
k -n data get pvc orders -o yaml
k get volumeattachments
```{{copy}}

Compare UID, volume identity, mode, capacity and class. Confirm backup, no writer and no competing claim. Preselect the volume in the new claim. Follow S3 to replace the stale reservation under controlled conditions. Confirm the PV records the new claim UID and verify known data.

</details>

Terminal help: `startexam help L21a`
