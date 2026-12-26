Create Pod `report` in namespace `restricted7` with container `report` using image `busybox:1.36` running for `3600` seconds:
- Comply with the namespace `restricted` Pod Security Standard without modifying namespace labels.
- Run as non-root UID `10001` with `seccompProfile` `RuntimeDefault`, `allowPrivilegeEscalation: false`, and all capabilities dropped (`ALL`).

Keep `pod-security.kubernetes.io/enforce=restricted` on namespace `restricted7`.

Select **Check** when finished.

<details><summary>Tip</summary>

Wait for Running before exec. Expect UID 10001. Check every container.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the rejection field by field. Check the container user, escalation, dropped capabilities and seccomp together. Keep the namespace policy and prove the running UID after admission.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod security standards**. Choose [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/), then use Ctrl+F for `runAsNonRoot`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

The restricted7 namespace is already labeled. Preserve its policy.

**Diagnose the assigned namespace**

```bash
alias k=kubectl
k get ns restricted7 --show-labels
k -n restricted7 auth can-i create pods
k -n restricted7 run report --image=busybox:1.36 \
  --dry-run=server --command -- sleep 3600
```{{copy}}

RBAC allowed creation. Admission rejected four settings. Generate a local draft.

```bash
alias k=kubectl
k -n restricted7 run report --image=busybox:1.36 --restart=Never \
  --dry-run=client -o yaml --command -- sleep 3600 > report.yaml
vi report.yaml
```{{copy}}

**report.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: report
  namespace: restricted7
spec:
  restartPolicy: Never
  securityContext:
    runAsNonRoot: true
    runAsUser: 10001
    seccompProfile:
      type: RuntimeDefault
  containers:
    - name: report
      image: busybox:1.36
      command: ["sleep", "3600"]
      securityContext:
        allowPrivilegeEscalation: false
        capabilities:
          drop:
            - ALL
```{{copy}}

```bash
alias k=kubectl
k apply --dry-run=server -f report.yaml
k apply -f report.yaml
k -n restricted7 wait pod/report --for=condition=Ready --timeout=90s
k -n restricted7 exec report -- id
```{{copy}}

Wait for Running before exec. Expect UID 10001. Check every container.

</details>

Terminal help: startexam help W19
