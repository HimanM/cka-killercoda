Pod `ci-runner` in namespace `ci-audit` runs under ServiceAccount `runner` and must list Pods in `ci-audit`, but its logs report authorization errors.

- Grant the minimal namespaced RBAC permissions required so `ci-runner` succeeds.
- Do not use wildcard verbs or resources, do not grant Secret access, and do not create cluster-wide grants.

Select **Check** when finished.

<details><summary>Tip</summary>

Read ci-runner logs to identify the exact API verb and resource being denied, then verify permissions with kubectl auth can-i.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

HTTP 403 responses in Pod logs identify an RBAC authorization denial for the Pod's ServiceAccount. Inspect the target namespace, API group, resource, and verb, then bind a minimal namespaced Role and verify with kubectl auth can-i.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **using rbac authorization**. Choose [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/), then use Ctrl+F for `RoleBinding`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect Pod logs and ServiceAccount identity**

```bash
kubectl -n ci-audit logs ci-runner --tail=10
kubectl -n ci-audit get pod ci-runner -o jsonpath='{.spec.serviceAccountName}{"\n"}'
kubectl -n ci-audit auth can-i list pods --as=system:serviceaccount:ci-audit:runner
```{{copy}}

The logs show `HTTP 403` when listing Pods in `ci-audit`.

**Minimal namespaced Role and RoleBinding**

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-lister
  namespace: ci-audit
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["list"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: runner-pod-lister
  namespace: ci-audit
subjects:
  - kind: ServiceAccount
    name: runner
    namespace: ci-audit
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: Role
  name: pod-lister
```{{copy}}

**02   Apply RBAC and confirm HTTP 200 in Pod logs**

```bash
kubectl apply -f rbac.yaml
kubectl -n ci-audit auth can-i list pods --as=system:serviceaccount:ci-audit:runner
kubectl -n ci-audit logs ci-runner --tail=5
```{{copy}}

</details>

Terminal help: startexam help T41
