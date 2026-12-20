## L20b · Sidecar paths and admission rules

Repair 42   /   An admission rejection names runAsNonRoot, capabilities and seccomp. No Pod exists to describe.

Make ~/rejected.yaml comply with restricted admission. Create shop/safe and keep the namespace policy. Use non-root UID 1000.

Select **Check** after solving. For details run `verifyexam L20b`. Read the prompt again with `cat ~/L20b.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help L20b`
