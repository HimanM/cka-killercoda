## L17a · Discovery and reconciliation fail differently

Repair 25   /   A newly installed kind reports no matches even though a CRD with that plural exists.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which boolean in each CRD version determines whether clients can call it?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L17a.answer`

Select **Check** after solving. For details run `verifyexam L17a`. Read the prompt again with `cat ~/L17a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L17a.answer`

```plain
served
```{{copy}}

```bash
alias k=kubectl
k get crd certificates.cert-manager.io -o yaml
k api-resources --api-group=cert-manager.io
k explain certificate.spec --api-version=cert-manager.io/v1 --recursive
```{{copy}}

Check Established, group, kind, served versions and scope. Select a served version in the file and verify its schema. If registration is still settling, wait for Established before retrying the server dry run.

</details>

Terminal help: `startexam help L17a`
