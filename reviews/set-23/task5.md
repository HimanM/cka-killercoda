## L21a · Keep the correct disk and class

Repair 37   /   A replacement PVC has the original name but remains Pending against a Released, Retain volume.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Name the stale PV spec reference field and identity key within it

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L21a.answer`

Select **Check** after solving. For details run `verifyexam L21a`. Read the prompt again with `cat ~/L21a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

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
