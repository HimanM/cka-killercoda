## L20b · Sidecar paths and admission rules

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 42   /   An admission rejection names runAsNonRoot, capabilities and seccomp. No Pod exists to describe.

**Question**

Give runAsNonRoot, the capabilities drop entry and the runtime default seccomp type

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L20b.answer`

Select **Check** after solving. For details run `verifyexam L20b`. Read the prompt again with `cat ~/L20b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the rejection field by field. Check the container user, escalation, dropped capabilities and seccomp together. Keep the namespace policy and prove the running UID after admission.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **pod security standards**. Choose [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/), then use Ctrl+F for `runAsNonRoot`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L20b.answer`

```plain
true ALL RuntimeDefault
```{{copy}}

```bash
alias k=kubectl
k get ns shop --show-labels
k -n shop describe rs
k apply --dry-run=server -f proposed-pod.yaml
```{{copy}}

Use a non-root-compatible image. Set runAsNonRoot and RuntimeDefault seccomp in the Pod securityContext. Drop ALL capabilities and disable privilege escalation for each affected container. Apply to the owning template. Check the next admitted Pod.

A dry run of a Deployment can succeed while admission later rejects its Pods. Check ReplicaSet events.

</details>

Terminal help: `startexam help L20b`
