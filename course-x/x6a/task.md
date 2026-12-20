## X6a · Grant access without widening scope

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   Bind an existing ClusterRole named reports-view to the audit ServiceAccount from tools. Grant access in reports only. Prove that it can read Pods in reports and cannot do so in shop.

**Question**

Give the binding kind, binding namespace and subject namespace

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X6a.answer`

Select **Check** after solving. For details run `verifyexam X6a`. Read the prompt again with `cat ~/X6a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A RoleBinding’s roleRef is immutable. If it points to the wrong role, plan a controlled replacement while preserving the intended subjects. Avoid adding a second grant that leaves the old privilege active.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start with the caller and the target namespace. The binding belongs where access is needed even if its subject lives elsewhere. Test one requested action and one broader action as that exact identity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **RBAC authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `RoleBinding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X6a.answer`

```plain
RoleBinding reports tools
```{{copy}}

**Answer A   Bind in the destination**

```bash
alias k=kubectl
k get clusterrole reports-view -o yaml
k -n tools get sa audit
k -n reports create rolebinding report-audit \
  --clusterrole=reports-view --serviceaccount=tools:audit
k -n reports auth can-i get pods --as="system:serviceaccount:tools:audit"
k -n shop auth can-i get pods --as="system:serviceaccount:tools:audit"
```{{copy}}

Check the referenced role’s actual rules first. The subject lives in tools. The RoleBinding lives in reports. Other grants can affect the negative check.

**Check the API group and exact verbs in a Role**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list"]
```

</details>

Terminal help: `startexam help X6a`
