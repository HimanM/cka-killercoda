**Written checkpoint.** No cluster resources are provisioned.

Work through a two-hour timed exam circuit on prepared disposable Debian lab hosts, preparing all inputs beforehand and reserving the final minutes for verification.

Circuit order: `F4`, `W16`, `W7`, `P2`, `P18`, `G5`, `J13`, `S3`, `A4`, `T2`, and `T12`. Tasks finish at minute `110` of `120`.

### Question

Name the first drill, final drill and minutes reserved for review in the main circuit

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/F9.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

In the real exam follow its displayed timer, tasks and allowed resources.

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

You can substitute an upgrade, PodDisruptionBudget, and worker-join drill on a separate resettable cluster. Rehearse the upgrade order, PDB decision and worker join on a separate resettable cluster.

In the real exam follow its displayed timer, tasks and allowed resources. In the real exam follow its displayed timer, tasks and allowed resources.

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

Terminal help: startexam help F9
