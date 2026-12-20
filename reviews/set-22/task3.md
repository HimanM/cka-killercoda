## L17a · Discovery and reconciliation fail differently

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 25   /   A newly installed kind reports no matches even though a CRD with that plural exists.

**Question**

Which boolean in each CRD version determines whether clients can call it?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L17a.answer`

Select **Check** after solving. For details run `verifyexam L17a`. Read the prompt again with `cat ~/L17a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare group, served version and kind with API discovery. A missing mapping is earlier than reconciliation. Wait for the definition to be Established before retrying the custom object.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **custom resource definitions**. Choose [Extend the Kubernetes API with CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/), then use Ctrl+F for `served`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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
