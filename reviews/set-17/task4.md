## L2b · Scheduling filters and deliberate holds

Repair 36   /   The queue controller has approved one of two scheduling gates. Let the job advance only past that gate.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Name the Pod spec array that must keep the other gate

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L2b.answer`

Select **Check** after solving. For details run `verifyexam L2b`. Read the prompt again with `cat ~/L2b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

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
