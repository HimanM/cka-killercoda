## L11a · Access denied and kubelet identity

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 17   /   The audit account can get Pods but receives Forbidden for logs in shop.

**Question**

Give the RBAC subresource and required read verb

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L11a.answer`

Select **Check** after solving. For details run `verifyexam L11a`. Read the prompt again with `cat ~/L11a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A Pod read and its log stream are distinct authorization checks. Test get on the logs subresource as the bound account, then confirm the same account cannot read Secrets.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **RBAC authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `pods/log`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L11a.answer`

```plain
pods/log get
```{{copy}}

```bash
alias k=kubectl
k -n shop auth can-i get pods --subresource=log \
  --as=system:serviceaccount:shop:audit
k -n shop get role,rolebinding
```{{copy}}

Inspect the effective binding. Grant get on pods/log in the core API group through the intended namespaced Role. Preserve existing Pod access. Repeat the check and confirm that reading Secrets is still denied.

</details>

Terminal help: `startexam help L11a`
