## X25b · Delayed provisioning and an empty class

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

B   A new static claim must avoid all dynamic provisioning even though the cluster has a default class. What value goes into the PVC?

**Question**

Give the storageClassName value as a double-quoted empty string

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X25b.answer`

Select **Check** after solving. For details run `verifyexam X25b`. Read the prompt again with `cat ~/X25b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

WaitForFirstConsumer is a timing rule. The empty class is a provisioning choice. Diagnose those separately.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Match requested capacity, mode, class and access before binding. An omitted class can acquire the default. Use an explicit empty class when required and verify both sides of the binding.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `volumeName`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X25b.answer`

```plain
""
```{{copy}}

**Answer B   Request a classless volume**

**inside the PVC spec**

```yaml
storageClassName: ""
volumeName: scratch-old
```{{copy}}

Confirm scratch-old is classless, available and compatible with the requested size, volumeMode and access modes. An omitted field may acquire the default class. The empty string requests no class.

WaitForFirstConsumer is a timing rule. The empty class is a provisioning choice. Diagnose those separately.

</details>

Terminal help: `startexam help X25b`
