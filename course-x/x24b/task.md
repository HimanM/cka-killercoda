## X24b · Place replicas without violating admission

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   In dev a ReplicaSet reports a restricted Pod Security violation. The application runs as UID 1000 and needs no extra capabilities. What changes belong in the template?

**Question**

Give the seccomp profile, dropped capability set and allowPrivilegeEscalation value

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X24b.answer`

Select **Check** after solving. For details run `verifyexam X24b`. Read the prompt again with `cat ~/X24b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

FailedCreate means admission can block the Pod before scheduling begins. No node label can correct a security admission rejection.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Trace Deployment to ReplicaSet events. FailedCreate indicates admission stopped creation before scheduling. Compare required fields and namespace usage with quota hard limits before changing node capacity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **resource quotas**. Choose [Resource Quotas](https://kubernetes.io/docs/concepts/policy/resource-quotas/), then use Ctrl+F for `quota`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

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

**Compare namespace usage against quota**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  hard:
    requests.cpu: "2"
  used:
    requests.cpu: 1900m
```

</details>

Terminal help: `startexam help X24b`
