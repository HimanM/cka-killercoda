## L2b · Scheduling filters and deliberate holds

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 36   /   The queue controller has approved one of two scheduling gates. Let the job advance only past that gate.

**Question**

Name the Pod spec array that must keep the other gate

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L2b.answer`

Select **Check** after solving. For details run `verifyexam L2b`. Read the prompt again with `cat ~/L2b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inspect all gate names and identify the one the task authorizes you to release. Preserve the other controller’s gate and the Pod UID. A remaining gate can correctly keep the Pod unbound.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **scheduling gates**. Choose [Pod Scheduling Readiness](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-scheduling-readiness/), then use Ctrl+F for `schedulingGates`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L2b.answer`

```plain
schedulingGates
```{{copy}}

```bash
alias k=kubectl
k -n shop get pod held -o yaml
k -n shop edit pod held
k -n shop describe pod held
```{{copy}}

Remove only the approved entry under spec.schedulingGates. Leave the other name intact. SchedulingGated is still correct with a remaining gate. Once the owning controller releases the last one, look for a Scheduled event or a new capacity error.

Check schedulerName too. A missing custom scheduler can leave an ungated Pod with no scheduling attempt.

</details>

Terminal help: `startexam help L2b`
