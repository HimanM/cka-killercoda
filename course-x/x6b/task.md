## X6b · Grant access without widening scope

B   User lina may fetch only the ConfigMap named banner in shop. Deny listing and reading other ConfigMaps. Assume no existing grants.

Create the narrow grant for lina in shop.

Select **Check** after solving. For details run `verifyexam X6b`. Read the prompt again with `cat ~/X6b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A RoleBinding’s roleRef is immutable. If it points to the wrong role, plan a controlled replacement while preserving the intended subjects. Avoid adding a second grant that leaves the old privilege active.

</details>

<details><summary>Solution and commands</summary>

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

</details>

Terminal help: `startexam help X6b`
