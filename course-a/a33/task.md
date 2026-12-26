Create ServiceAccount `reviewer` in namespace `studio`. In namespace `review`, create Role `catalog` and RoleBinding `catalog` granting `reviewer` only `get` and `list` on `pods` and `services` in `review`. Ensure `reviewer` has no Pod or Service access in `studio` and no access to Secrets.

Select **Check** when finished.

<details><summary>Tip</summary>

The subject namespace identifies the account. The binding namespace is where the permission applies.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Start with the requested scope. A namespaced binding can name an account from a different namespace. Test the full service account identity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **service accounts**. Choose [Service Accounts](https://kubernetes.io/docs/concepts/security/service-accounts/), then use Ctrl+F for `RoleBinding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Create the three objects**

```bash
kubectl -n studio create sa reviewer
kubectl -n review create role catalog \
  --verb=get,list --resource=pods,services
kubectl -n review create rolebinding catalog \
  --role=catalog --serviceaccount=studio:reviewer
```{{copy}}

Both resources are in the core API group. A Role in studio would authorize requests in the wrong namespace. Keep the subject as studio:reviewer even though the binding lives in review.

**02   Test permitted and forbidden requests**

```bash
kubectl auth can-i list services -n review \
  --as=system:serviceaccount:studio:reviewer
kubectl auth can-i get pods -n review \
  --as=system:serviceaccount:studio:reviewer
kubectl auth can-i get pods -n studio \
  --as=system:serviceaccount:studio:reviewer
kubectl auth can-i get secrets -n review \
  --as=system:serviceaccount:studio:reviewer
```{{copy}}

Expect yes, yes, no, no. A negative test can exit with a nonzero status. Run each separately. If an unexpected yes remains, inspect other bindings for the same identity.

**Binding subject**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
subjects:
  - kind: ServiceAccount
    name: reviewer
    namespace: studio
```

</details>

Terminal help: startexam help A33
