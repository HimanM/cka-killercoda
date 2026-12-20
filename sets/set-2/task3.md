## q8 · Application repair

Create Role observe with one rule for get and list on core Pods only. Bind it to ServiceAccount audit via RoleBinding audit-read. Confirm Pod list and denied Secret read.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

Select **Check** after solving. For details run `verifyexam q8`. Read the prompt again with `cat ~/q8.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 2. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start with the caller and the target namespace. The binding belongs where access is needed even if its subject lives elsewhere. Test one requested action and one broader action as that exact identity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **RBAC authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `RoleBinding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Answer B3   Bind the existing ServiceAccount

```bash
kubectl -n repair create role observe --verb=get,list --resource=pods
kubectl -n repair create rolebinding audit-read --role=observe \
  --serviceaccount=repair:audit
kubectl -n repair auth can-i list pods --as="system:serviceaccount:repair:audit"
kubectl -n repair auth can-i get secrets \
  --as="system:serviceaccount:repair:audit"
```{{copy}}

> **Tip** Expect yes and no. The Role name and RoleBinding name are different. RoleBindings reference a Role or ClusterRole, while the subjects identify who receives its permissions.


# K8 · Answers B4 and B5  /  verify the fix

**Check the API group and exact verbs in a Role**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list"]
```

</details>

Terminal help: `startexam help q8`
