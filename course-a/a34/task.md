ServiceAccount `observer` in namespace `studio` cannot watch Deployments across namespaces. Repair ClusterRole `cka-inventory` in place to grant exactly `get`, `list`, and `watch` on `deployments` cluster-wide. Keep ClusterRoleBinding `cka-inventory` and the ClusterRole identity intact.

Select **Check** when finished.

<details><summary>Tip</summary>

A correct verb on the wrong API group still produces Forbidden.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Deployment requests use the apps API group. Inspect the binding subject, role reference and rule separately before editing access.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **using rbac authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `ClusterRoleBinding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Isolate the incorrect rule**

```bash
kubectl get clusterrolebinding cka-inventory -o yaml
kubectl get clusterrole cka-inventory -o yaml
kubectl api-resources --api-group=apps
kubectl edit clusterrole cka-inventory
```{{copy}}

The binding already points to observer. Replace the entire rules list in the editor. Retaining the original delete verb or appending a second rule would keep unwanted permissions.

**Replacement rules**

```yaml
rules:
  - apiGroups: ["apps"]
    resources: ["deployments"]
    verbs: ["get", "list", "watch"]
```{{copy}}

**02   Test both boundaries**

```bash
kubectl auth can-i watch deployments.apps -A \
  --as=system:serviceaccount:studio:observer
kubectl auth can-i delete deployments.apps -n studio \
  --as=system:serviceaccount:studio:observer
kubectl auth can-i get secrets -n default \
  --as=system:serviceaccount:studio:observer
```{{copy}}

The expected sequence is yes, no, no. ClusterRoleBinding grants across namespaces. A RoleBinding would limit the scope even if it referenced the same ClusterRole.

</details>

Terminal help: startexam help A34
