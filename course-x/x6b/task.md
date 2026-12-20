## X6b · Grant access without widening scope

B   User lina may fetch only the ConfigMap named banner in shop. Deny listing and reading other ConfigMaps. Assume no existing grants.

Create the narrow grant for lina in shop.

Select **Check** after solving. For details run `verifyexam X6b`. Read the prompt again with `cat ~/X6b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A RoleBinding’s roleRef is immutable. If it points to the wrong role, plan a controlled replacement while preserving the intended subjects. Avoid adding a second grant that leaves the old privilege active.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the API group and verb first. Restrict a named read with resourceNames. Test a different object as the same user because a broad grant in another binding can still allow it.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **RBAC authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `resourceNames`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Answer B   Restrict the resource name**

```bash
alias k=kubectl
k -n shop create role banner-reader --verb=get \
  --resource=configmaps --resource-name=banner
k -n shop create rolebinding lina-banner \
  --role=banner-reader --user=lina
k -n shop auth can-i get configmap/banner --as=lina
k -n shop auth can-i get configmap/other --as=lina
k -n shop auth can-i list configmaps --as=lina
```{{copy}}

Expect yes, no, no. Inspect the verbs and resourceNames fields if the result differs. Use A4 for separate Pod and log permissions.

A RoleBinding’s roleRef is immutable. If it points to the wrong role, plan a controlled replacement while preserving the intended subjects. Avoid adding a second grant that leaves the old privilege active.

**Check the API group and exact verbs in a Role**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list"]
```

</details>

Terminal help: `startexam help X6b`
