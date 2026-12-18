## X24b · Place replicas without violating admission

B   In dev a ReplicaSet reports a restricted Pod Security violation. The application runs as UID 1000 and needs no extra capabilities. What changes belong in the template?

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the seccomp profile, dropped capability set and allowPrivilegeEscalation value

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X24b.answer`

Select **Check** after solving. For details run `verifyexam X24b`. Read the prompt again with `cat ~/X24b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

FailedCreate means admission can block the Pod before scheduling begins. No node label can correct a security admission rejection.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/X24b.answer`

```plain
RuntimeDefault ALL false
```{{copy}}

**Answer B   Fix the admitted Pod**

```bash
alias k=kubectl
k get ns dev --show-labels
k -n dev describe rs
k -n dev edit deploy worker
```{{copy}}

Set Pod securityContext.runAsNonRoot to true, runAsUser to 1000 and seccompProfile.type to RuntimeDefault. Set allowPrivilegeEscalation to false and capabilities.drop to ["ALL"] inside each container’s securityContext. Check init containers too. Verify the new ReplicaSet creates Pods and they become ready.

FailedCreate means admission can block the Pod before scheduling begins. No node label can correct a security admission rejection.

</details>

Terminal help: `startexam help X24b`
