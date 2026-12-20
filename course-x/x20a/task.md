## X20a · Stop a bad rollout and pause a good one

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   The shop/web Deployment switched to a missing tag. Roll it back to the verified second revision. Preserve configuration changes outside the Pod template.

**Question**

Give the rollout undo flag for the requested revision

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X20a.answer`

Select **Check** after solving. For details run `verifyexam X20a`. Read the prompt again with `cat ~/X20a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A paused rollout must be resumed before undo. If the task starts with a deliberately paused workload, confirm the intended final state before resuming it.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read history before undoing a change. Pick the revision containing the working template and confirm the new ReplicaSet reaches Ready. Undo creates a new revision and does not repair external configuration.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **deployments**. Choose [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), then use Ctrl+F for `rollout history`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X20a.answer`

```plain
--to-revision=2
```{{copy}}

**Answer A   Inspect the revision before undoing it**

```bash
alias k=kubectl
k -n shop rollout history deploy/web
k -n shop rollout history deploy/web --revision=2
k -n shop get rs,pods -l app=web
k -n shop rollout undo deploy/web --to-revision=2
k -n shop rollout status deploy/web --timeout=90s
k -n shop get deploy web -o wide
```{{copy}}

Verify the image and application response. A rollback restores a Pod template. It cannot recover an older ConfigMap value stored under the same name. Check the live configuration separately.

**Compare desired, updated and available replicas**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  replicas: 3
status:
  updatedReplicas: 3
  availableReplicas: 2
```

</details>

Terminal help: `startexam help X20a`
