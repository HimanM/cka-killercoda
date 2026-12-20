## L11a · Access denied and kubelet identity

Repair 17   /   The audit account can get Pods but receives Forbidden for logs in shop.

In shop repair the audit Role. Permit get on pods/log while retaining Pod read and denying Secret read. Keep the existing binding.

Select **Check** after solving. For details run `verifyexam L11a`. Read the prompt again with `cat ~/L11a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The log endpoint is a subresource.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A Pod read and its log stream are distinct authorization checks. Test get on the logs subresource as the bound account, then confirm the same account cannot read Secrets.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **RBAC authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `pods/log`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
kubectl -n shop edit role audit
kubectl -n shop auth can-i get pods --subresource=log --as=system:serviceaccount:shop:audit
```{{copy}}

Include pods/log in the existing get rule. Do not add Secrets.

**Check the API group and exact verbs in a Role**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list"]
```

</details>

Terminal help: `startexam help L11a`
