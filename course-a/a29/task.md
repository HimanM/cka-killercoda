## A29 · Grant access from a different namespace

The ServiceAccount reader already exists in ui. Permit it to list Pods in shop and read a known Pod’s log through the API. Do not grant get on Pods, read access elsewhere or access to Secrets. No prior grants exist.

ServiceAccount ui/reader is ready. Keep the grant inside shop.

Select **Check** after solving. For details run `verifyexam A29`. Read the prompt again with `cat ~/A29.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the actual Pod name. An interactive logs client may also read Pod metadata. If the requirement includes that operation, add get on pods as in A4. Check existing grants before interpreting a surprising yes.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start with the caller and the target namespace. The binding belongs where access is needed even if its subject lives elsewhere. Test one requested action and one broader action as that exact identity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **RBAC authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `RoleBinding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Generate a draft in the namespace holding the data**

```bash
alias k=kubectl
k -n ui get sa reader
k -n shop create role view-logs --verb=list --resource=pods \
  --dry-run=client -o yaml > view-logs.yaml
vi view-logs.yaml
```{{copy}}

**view-logs.yaml**

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: view-logs
  namespace: shop
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["list"]
  - apiGroups: [""]
    resources: ["pods/log"]
    verbs: ["get"]
```{{copy}}

**02   Bind the original identity and test its boundary**

```bash
alias k=kubectl
k apply -f view-logs.yaml
k -n shop create rolebinding reader-logs --role=view-logs \
  --serviceaccount=ui:reader
k -n shop auth can-i list pods --as=system:serviceaccount:ui:reader
k -n shop auth can-i get pods --subresource=log \
  --as=system:serviceaccount:ui:reader
k -n shop auth can-i get pods --as=system:serviceaccount:ui:reader
k -n shop auth can-i get secrets --as=system:serviceaccount:ui:reader
k -n data auth can-i list pods --as=system:serviceaccount:ui:reader
```{{copy}}

The expected answers are yes, yes, no, no, no. An administrator with impersonation rights can test the exact log endpoint for a known Pod and container.

```bash
alias k=kubectl
k --as=system:serviceaccount:ui:reader \
  get --raw='/api/v1/namespaces/shop/pods/web/log?container=nginx'
```{{copy}}

Use the actual Pod name. An interactive logs client may also read Pod metadata. If the requirement includes that operation, add get on pods as in A4. Check existing grants before interpreting a surprising yes.

</details>

Terminal help: `startexam help A29`
