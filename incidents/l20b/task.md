Update `~/rejected.yaml` so Pod `safe` in namespace `shop` complies with `restricted` Pod Security Admission using non-root UID `1000`, then create Pod `safe` and verify it becomes `Ready`.

Preserve the `pod-security.kubernetes.io/enforce=restricted` policy on namespace `shop`.

Select **Check** when finished.

<details><summary>Tip</summary>

Use the admission rejection to find each required setting.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the rejection field by field. Check the container user, escalation, dropped capabilities and seccomp together. Keep the namespace policy and prove the running UID after admission.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod security standards**. Choose [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/), then use Ctrl+F for `runAsNonRoot`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
vi ~/rejected.yaml
kubectl create -f ~/rejected.yaml
```{{copy}}

Under the container add

```yaml
securityContext:
  runAsNonRoot: true
  runAsUser: 1000
  allowPrivilegeEscalation: false
  capabilities:
    drop:
    - ALL
  seccompProfile:
    type: RuntimeDefault
```{{copy}}

</details>

Terminal help: startexam help L20b
