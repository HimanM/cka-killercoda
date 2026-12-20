## m3 · Timed case 03

Grant mira get and list on Pods and get on Pod logs in shop. Verify both log and list access. Check that deleting Pods, reading Secrets and listing Pods in data remain denied.

Grant permissions to mira only in shop. The shop and data namespaces are ready. Assume mira has no existing grants. The admin may impersonate mira.

Select **Check** after solving. For details run `verifyexam m3`. Read the prompt again with `cat ~/m3.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If you cannot identify the next check after a few minutes, flag the task. Record the specific command you want to run on return.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start with the caller and the target namespace. The binding belongs where access is needed even if its subject lives elsewhere. Test one requested action and one broader action as that exact identity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **RBAC authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `RoleBinding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**03   Two rules, one binding**

The Role and its binding belong to shop. The log subresource gets only get. Run each authorization test individually because a denied test returns a nonzero status.

**reader.yaml**

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: reader
  namespace: shop
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list"]
  - apiGroups: [""]
    resources: ["pods/log"]
    verbs: ["get"]
```{{copy}}

```bash
alias k=kubectl
k apply -f reader.yaml
kubectl -n shop create rolebinding mira-read --role=reader --user=mira
kubectl -n shop auth can-i get pods --subresource=log --as=mira
kubectl -n shop auth can-i list pods --as=mira
kubectl -n shop auth can-i delete pods --as=mira
kubectl -n shop auth can-i get secrets --as=mira
kubectl -n data auth can-i list pods --as=mira
```{{copy}}

Expect yes, yes, no, no, no for an otherwise unprivileged user.

</details>

Terminal help: `startexam help m3`
