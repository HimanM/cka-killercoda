## L21b · Keep the correct disk and class

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Repair 38   /   Two classes are marked default. Future claims must use fast. A bound claim must keep its existing storage.

**Question**

Which StorageClass annotation controls default selection?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L21b.answer`

Select **Check** after solving. For details run `verifyexam L21b`. Read the prompt again with `cat ~/L21b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the default-class annotations on every class and preserve existing names. Multiple defaults can select the newest class for a new claim. Verify exactly one default after the change.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **storage classes**. Choose [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), then use Ctrl+F for `default`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L21b.answer`

```plain
storageclass.kubernetes.io/is-default-class
```{{copy}}

```bash
alias k=kubectl
k get sc
k describe sc fast
k describe sc old
k annotate sc old storageclass.kubernetes.io/is-default-class=false --overwrite
```{{copy}}

First confirm fast is already default. Change only the obsolete annotation. Generate a new test claim without specifying a class and inspect its assigned storageClassName. Existing bound claims do not migrate. An explicit empty class opts out of default provisioning.

An omitted storageClassName and an empty string differ. A classless prebound claim should explicitly match the classless PV.

</details>

Terminal help: `startexam help L21b`
