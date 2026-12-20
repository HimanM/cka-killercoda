## F9 · A second two-hour rehearsal

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Run this circuit on prepared disposable Debian lab hosts. Each row opens the relevant worked lesson. Prepare the inputs before starting. The minutes are study targets.

Circuit order: F4, W16, W7, P2, P18, G5, J13, S3, A4, T2 and T12. Tasks finish at minute 110 of 120.

**Question**

Name the first drill, final drill and minutes reserved for review in the main circuit

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/F9.answer`

Select **Check** after solving. For details run `verifyexam F9`. Read the prompt again with `cat ~/F9.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

In the real exam follow its displayed timer, tasks and allowed resources. This book and the GitHub exercises are preparation materials.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Verify the context and starting objects before counting an attempt. Reusing an old session can leave successful objects behind or trigger AlreadyExists. Course controls are explained in K20. The kubectl reference covers the terminal checks.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `context`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/F9.answer`

```plain
F4 T12 10
```{{copy}}

**110–120   Check each deliverable**

Return to the assigned host. Compare file paths, object names, namespace, desired and available replicas, actual listener ports, data and access checks. Confirm that host settings survive a service restart where requested. Record one mistaken assumption and the command that corrected it.

**Alternative sequence**

Replace the packaging and traffic interval with A8, W9 and A6. Rehearse the upgrade order, PDB decision and worker join on a separate resettable cluster.

In the real exam follow its displayed timer, tasks and allowed resources. This book and the GitHub exercises are preparation materials.

**Check the active context and its user**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
current-context: practice
contexts:
  - name: practice
    context:
      cluster: lab
      user: learner
      namespace: shop
```

</details>

Terminal help: `startexam help F9`
