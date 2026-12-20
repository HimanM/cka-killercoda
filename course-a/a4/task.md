## A4 · Grant only the access requested

Allow mira to get and list Pods and read their logs in shop. Do not permit deleting Pods, reading Secrets or accessing Pods in data. Assume no existing grants.

Create namespaced access for mira. The grader checks all required allow and deny results.

Select **Check** after solving. For details run `verifyexam A4`. Read the prompt again with `cat ~/A4.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A RoleBinding may reference a ClusterRole while keeping access to namespaced resources local. For a ServiceAccount use --serviceaccount=shop:robot and test as system:serviceaccount:shop:robot.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start with the caller and the target namespace. The binding belongs where access is needed even if its subject lives elsewhere. Test one requested action and one broader action as that exact identity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **RBAC authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `RoleBinding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Generate the first rule and append the second**

```bash
alias k=kubectl
k -n shop create role reader --verb=get,list --resource=pods \
  --dry-run=client -o yaml > reader.yaml
vi reader.yaml
```{{copy}}

A request to list Pods goes to the pods resource. Fetching the logs of one Pod is a get on pods/log. Separate rules prevent an unnecessary list permission on the log subresource.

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
kubectl apply -f reader.yaml
kubectl -n shop create rolebinding mira-read --role=reader --user=mira
kubectl -n shop auth can-i list pods --as=mira
kubectl -n shop auth can-i get pods --subresource=log --as=mira
kubectl -n shop auth can-i delete pods --as=mira
kubectl -n shop auth can-i get secrets --as=mira
kubectl -n data auth can-i get pods --as=mira
```{{copy}}

**Check the boundary**

Expect yes, yes, no, no, no. Impersonation requires permission. A surprising yes means another binding may grant access. Kubernetes RBAC is additive. Inspect RoleBindings and ClusterRoleBindings before changing existing policy.

A RoleBinding may reference a ClusterRole while keeping access to namespaced resources local. For a ServiceAccount use --serviceaccount=shop:robot and test as system:serviceaccount:shop:robot.

</details>

Terminal help: `startexam help A4`
