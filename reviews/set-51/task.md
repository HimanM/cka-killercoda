## X26a · One node, one Pod and one retained disk

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A   Two Pods on the same worker mount a ReadWriteOnce claim. The task needs a single writer Pod cluster-wide. Explain the observation and choose a suitable mode for a new claim.

**Question**

Current and desired Kubernetes access modes, in full

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X26a.answer`

Select **Check** after solving. For details run `verifyexam X26a`. Read the prompt again with `cat ~/X26a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Retain preserves a storage asset after release. It cannot protect against application writes or disk failure. A backup still needs a separate recovery test.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Determine whether the access restriction applies to one node or one Pod. Two Pods on the same node can share a ReadWriteOnce volume when the driver permits it. Check the requested exclusivity.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **persistent volumes**. Choose [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), then use Ctrl+F for `ReadWriteOnce`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/X26a.answer`

```plain
ReadWriteOnce ReadWriteOncePod
```{{copy}}

**Answer A   Read the access promise**

```bash
alias k=kubectl
k -n data get pods -o wide
k -n data get pvc journal -o yaml
k get pv journal-disk -o yaml
k get csidrivers
```{{copy}}

ReadWriteOnce permits read-write mounting by a single node. Multiple Pods on that same node can use the mount. For a supported CSI installation use ReadWriteOncePod for the new claim. Confirm the CSI components support it and plan a safe migration if existing data matters.

**new PVC spec fragment**

```yaml
accessModes:
  - ReadWriteOncePod
volumeMode: Filesystem
resources:
  requests:
    storage: 2Gi
```{{copy}}

</details>

Terminal help: `startexam help X26a`
