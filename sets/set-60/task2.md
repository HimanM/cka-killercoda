## W19 · Repair admission without lowering policy

Run busybox:1.36 for one hour in restricted7. Keep Restricted enforcement.

Name the Pod and container report. Use UID 10001 and RuntimeDefault seccomp.

Select **Check** after solving. For details run `verifyexam W19`. Read the prompt again with `cat ~/W19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Wait for Running before exec. Expect UID 10001. Check every container.

</details>

<details><summary>Solution and commands</summary>

**01   Fresh lab setup only**

```bash
alias k=kubectl
k create ns restricted7
k label ns restricted7 pod-security.kubernetes.io/enforce=restricted \
  pod-security.kubernetes.io/enforce-version=v1.37
```{{copy}}

**02   Diagnose the assigned namespace**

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
k -n restricted7 exec report -- id
```{{copy}}

Wait for Running before exec. Expect UID 10001. Check every container.

</details>

Terminal help: `startexam help W19`
