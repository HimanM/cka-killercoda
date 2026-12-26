Configure namespace-scoped workload creation permissions using a reusable `ClusterRole`.

- Create ClusterRole `workload-creator` granting only `create` on `deployments`, `statefulsets`, and `daemonsets` in API group `apps`.
- Create ServiceAccount `deployer` in namespace `ci-ops`.
- Create RoleBinding `deployer-bind` in namespace `ci-ops` binding ClusterRole `workload-creator` to ServiceAccount `deployer` in namespace `ci-ops`.
- Ensure `deployer` has no workload creation permissions in namespace `other-ops`.

Select **Check** when finished.

<details><summary>Tip</summary>

A `ClusterRole` defines reusable rules, while a `RoleBinding` restricts those permissions to the single namespace where the binding lives.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Binding a ClusterRole with a namespaced RoleBinding reuses common RBAC rules while restricting authorization to the binding's namespace, which you can confirm directly with kubectl auth can-i.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **using rbac authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `RoleBinding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Create the ClusterRole, ServiceAccount, and RoleBinding**

```bash
kubectl create clusterrole workload-creator \
  --verb=create \
  --resource=deployments.apps,statefulsets.apps,daemonsets.apps
kubectl -n ci-ops create serviceaccount deployer
kubectl -n ci-ops create rolebinding deployer-bind \
  --clusterrole=workload-creator \
  --serviceaccount=ci-ops:deployer
```{{copy}}

Using a `RoleBinding` in `ci-ops` limits the `ClusterRole` permissions strictly to `ci-ops`.

**02   Verify allowed and denied actions**

```bash
kubectl auth can-i create deployments.apps -n ci-ops --as=system:serviceaccount:ci-ops:deployer
kubectl auth can-i create statefulsets.apps -n ci-ops --as=system:serviceaccount:ci-ops:deployer
kubectl auth can-i create daemonsets.apps -n ci-ops --as=system:serviceaccount:ci-ops:deployer
kubectl auth can-i create deployments.apps -n other-ops --as=system:serviceaccount:ci-ops:deployer
kubectl auth can-i delete deployments.apps -n ci-ops --as=system:serviceaccount:ci-ops:deployer
kubectl auth can-i list deployments.apps -n ci-ops --as=system:serviceaccount:ci-ops:deployer
kubectl auth can-i get secrets -n ci-ops --as=system:serviceaccount:ci-ops:deployer
```{{copy}}

Expect `yes` for the three `create` checks in `ci-ops` and `no` for `other-ops`, `delete`, `list`, and `secrets`.

**ClusterRole and RoleBinding manifest**

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: workload-creator
rules:
  - apiGroups: ["apps"]
    resources: ["deployments", "statefulsets", "daemonsets"]
    verbs: ["create"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: deployer-bind
  namespace: ci-ops
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: workload-creator
subjects:
  - kind: ServiceAccount
    name: deployer
    namespace: ci-ops
```{{copy}}

</details>

Terminal help: startexam help A40
